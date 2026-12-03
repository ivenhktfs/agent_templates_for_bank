#!/usr/bin/env python3
"""Evaluate reviewed numeric covenant observations against approved thresholds."""

import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

OPERATORS = {'<', '<=', '>', '>=', '==', '!='}


def decimal_value(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvalidOperation('Expected a JSON number or decimal string.')
    result = Decimal(str(value))
    if not result.is_finite():
        raise InvalidOperation('Numeric values must be finite.')
    return result


def evaluate(payload):
    if not isinstance(payload, dict):
        raise ValueError('Top-level JSON value must be an object.')
    tests = payload.get('tests')
    if not payload.get('case_id') or not isinstance(tests, list) or not tests:
        raise ValueError('case_id and a non-empty tests array are required.')
    results = []
    seen = set()
    for index, test in enumerate(tests):
        path = f'tests[{index}]'
        if not isinstance(test, dict):
            raise ValueError(f'{path} must be an object.')
        for key in ['covenant_id', 'metric', 'operator', 'threshold', 'definition_reference', 'source_as_of']:
            if not test.get(key):
                raise ValueError(f'{path}.{key} is required.')
        covenant_id = test['covenant_id']
        if covenant_id in seen:
            raise ValueError(f'Duplicate covenant_id in test pack: {covenant_id}')
        seen.add(covenant_id)
        base = {
            'covenant_id': covenant_id,
            'facility_id': test.get('facility_id'),
            'metric': test['metric'],
            'operator': test['operator'],
            'threshold': test['threshold'],
            'actual_value': test.get('value'),
            'source_as_of': test['source_as_of'],
            'definition_reference': test['definition_reference'],
            'formula_manifest': test.get('formula_manifest'),
            'evidence_ids': test.get('evidence_ids', []),
            'legal_effect': 'not_determined'
        }
        manifest = test.get('formula_manifest')
        metadata_issue = None
        if test['operator'] not in OPERATORS:
            metadata_issue = 'unsupported_operator'
        elif not isinstance(manifest, dict) or any(not manifest.get(k) for k in ['id', 'version', 'approved_by']):
            metadata_issue = 'missing_formula_manifest'
        elif not isinstance(test.get('evidence_ids'), list) or not test.get('evidence_ids'):
            metadata_issue = 'missing_evidence'
        if metadata_issue:
            results.append({**base, 'status': 'not_testable', 'issue': metadata_issue})
            continue
        try:
            actual = decimal_value(test.get('value'))
            threshold = decimal_value(test['threshold'])
            op = test['operator']
            passed = {
                '<': actual < threshold, '<=': actual <= threshold,
                '>': actual > threshold, '>=': actual >= threshold,
                '==': actual == threshold, '!=': actual != threshold
            }[op]
            results.append({**base, 'status': 'pass' if passed else 'breach',
                            'review_note': 'Arithmetic threshold result only; Legal/Credit must determine contractual breach, cure, waiver, default, or enforcement.'})
        except InvalidOperation as exc:
            results.append({**base, 'status': 'not_testable', 'issue': str(exc)})
    counts = {status: sum(r['status'] == status for r in results) for status in ['pass', 'breach', 'not_testable']}
    return {
        'case_id': payload['case_id'],
        'case_version': payload.get('case_version'),
        'evaluated_at': payload.get('evaluated_at'),
        'results': results,
        'summary': counts,
        'status': 'complete' if counts['breach'] == 0 and counts['not_testable'] == 0 else 'review_required',
        'decision_boundary': 'No waiver, default, rating, ECL, enforcement, or customer-communication decision.'
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 covenant_evaluator.py input.json [output.json]')
        return 2
    try:
        payload = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        output = evaluate(payload)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({'status': 'input_error', 'error': str(exc)}, indent=2))
        return 2
    rendered = json.dumps(output, indent=2, ensure_ascii=False) + '\n'
    if len(sys.argv) == 3:
        Path(sys.argv[2]).write_text(rendered, encoding='utf-8')
    else:
        print(rendered, end='')
    return 0


if __name__ == '__main__':
    sys.exit(main())
