#!/usr/bin/env python3
"""Deterministic ratio calculator for reviewed corporate-credit formula packs.

The script records the supplied approval manifest but cannot verify the approval.
The Bank must independently approve formula definitions, inputs, and usage.
"""

import json
import sys
from decimal import Decimal, InvalidOperation, getcontext
from pathlib import Path

getcontext().prec = 34

FORMULAS = {
    'gross_margin': ('gross_profit', 'revenue', 'gross_profit / revenue'),
    'net_margin': ('net_profit', 'revenue', 'net_profit / revenue'),
    'current_ratio': ('current_assets', 'current_liabilities', 'current_assets / current_liabilities'),
    'debt_to_ebitda': ('debt', 'ebitda', 'debt / ebitda'),
    'debt_to_tnw': ('debt', 'tangible_net_worth', 'debt / tangible_net_worth'),
    'liabilities_to_assets': ('total_liabilities', 'total_assets', 'total_liabilities / total_assets'),
    'interest_coverage': ('ebitda', 'interest_expense', 'ebitda / interest_expense'),
    'debt_service_coverage_ratio': (
        'cash_flow_available_for_debt_service', 'scheduled_debt_service',
        'cash_flow_available_for_debt_service / scheduled_debt_service'
    ),
    'debt_to_equity': ('debt', 'total_equity', 'debt / total_equity')
}


def decimal_text(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvalidOperation('Numeric values must be JSON numbers or decimal strings, not booleans.')
    result = Decimal(str(value))
    if not result.is_finite():
        raise InvalidOperation('Numeric values must be finite.')
    return result


def format_decimal(value):
    rendered = format(value, 'f')
    if '.' in rendered:
        rendered = rendered.rstrip('0').rstrip('.')
    return rendered or '0'


def calculate(payload):
    if not isinstance(payload, dict):
        raise ValueError('Top-level JSON value must be an object.')
    manifest = payload.get('formula_manifest')
    if not isinstance(manifest, dict) or any(not manifest.get(k) for k in ['id', 'version', 'approved_by']):
        raise ValueError('formula_manifest requires id, version, and approved_by.')
    inputs = payload.get('inputs')
    if not isinstance(inputs, dict):
        raise ValueError('inputs must be an object.')
    requested = payload.get('requested')
    if not isinstance(requested, list) or not requested:
        raise ValueError('requested must be a non-empty array of formula IDs.')

    parsed = {}
    input_issues = []
    for key, value in inputs.items():
        try:
            parsed[key] = decimal_text(value)
        except InvalidOperation as exc:
            input_issues.append({'input': key, 'issue': str(exc)})

    results = []
    for formula_id in requested:
        if formula_id not in FORMULAS:
            results.append({'formula_id': formula_id, 'status': 'not_computable',
                            'issue': 'unsupported_formula'})
            continue
        numerator_key, denominator_key, expression = FORMULAS[formula_id]
        missing = [key for key in (numerator_key, denominator_key) if key not in parsed]
        base = {
            'formula_id': formula_id,
            'expression': expression,
            'formula_manifest': manifest,
            'inputs': {key: inputs.get(key) for key in (numerator_key, denominator_key)}
        }
        if missing:
            results.append({**base, 'status': 'not_computable',
                            'issue': 'missing_or_invalid_inputs', 'fields': missing})
            continue
        numerator = parsed[numerator_key]
        denominator = parsed[denominator_key]
        if denominator == 0:
            results.append({**base, 'status': 'not_computable', 'issue': 'zero_denominator'})
            continue
        if denominator < 0:
            results.append({**base, 'status': 'not_computable',
                            'issue': 'negative_denominator_requires_qualitative_review'})
            continue
        value = numerator / denominator
        results.append({**base, 'status': 'computed', 'result': format_decimal(value),
                        'review_note': 'Arithmetic only; analyst must assess input validity and interpretation.'})

    return {
        'case_id': payload.get('case_id'),
        'formula_manifest': manifest,
        'approval_verification': 'Manifest metadata recorded; approval not independently verified by this script.',
        'input_issues': input_issues,
        'results': results,
        'status': 'complete' if not input_issues and all(
            result['status'] == 'computed' for result in results
        ) else 'review_required'
    }


def main():
    if len(sys.argv) != 3:
        print('Usage: python3 financial_calcs.py input.json output.json')
        return 2
    try:
        payload = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        output = calculate(payload)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({'status': 'input_error', 'error': str(exc)}, indent=2))
        return 2
    Path(sys.argv[2]).write_text(json.dumps(output, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return 0


if __name__ == '__main__':
    sys.exit(main())
