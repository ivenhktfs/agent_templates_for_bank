#!/usr/bin/env python3
"""Evaluate a bounded, approved credit-policy rule pack without dynamic code."""

import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

FALSE_OUTCOMES = {'warning', 'fail', 'review_required'}
NUMERIC_OPERATORS = {'<', '<=', '>', '>='}
ALL_OPERATORS = NUMERIC_OPERATORS | {'==', '!=', 'in', 'not_in'}
VALUE_TYPES = {'number', 'string', 'boolean'}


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
    pack = payload.get('policy_pack')
    if not isinstance(pack, dict) or any(not pack.get(k) for k in ['id', 'version', 'effective_from', 'approved_by', 'source_locator']):
        raise ValueError('policy_pack requires id, version, effective_from, approved_by, and source_locator.')
    facts = payload.get('facts')
    rules = payload.get('rules')
    if not isinstance(facts, dict) or not isinstance(rules, list) or not rules:
        raise ValueError('facts must be an object and rules a non-empty array.')
    results = []
    seen = set()
    for index, rule in enumerate(rules):
        path = f'rules[{index}]'
        if not isinstance(rule, dict):
            raise ValueError(f'{path} must be an object.')
        for key in ['rule_id', 'fact', 'operator', 'on_false', 'value_type', 'source_locator']:
            if not rule.get(key):
                raise ValueError(f'{path}.{key} is required.')
        rule_id = rule['rule_id']
        if rule_id in seen:
            raise ValueError(f'Duplicate rule_id: {rule_id}')
        seen.add(rule_id)
        base = {
            'rule_id': rule_id,
            'fact': rule['fact'],
            'policy_pack': {'id': pack['id'], 'version': pack['version']},
            'source_locator': rule['source_locator'],
            'operator': rule['operator'],
            'threshold': rule.get('threshold')
        }
        if rule['operator'] not in ALL_OPERATORS:
            results.append({**base, 'outcome': 'unknown', 'issue': 'unsupported_operator'})
            continue
        if rule['on_false'] not in FALSE_OUTCOMES or rule['value_type'] not in VALUE_TYPES:
            raise ValueError(f'{path} has unsupported on_false or value_type.')
        if rule.get('applicable') is False:
            if not rule.get('applicability_rationale'):
                raise ValueError(f'{path}.applicability_rationale is required when applicable is false.')
            results.append({**base, 'outcome': 'not_applicable', 'rationale': rule['applicability_rationale']})
            continue
        fact = facts.get(rule['fact'])
        if not isinstance(fact, dict) or 'value' not in fact or not fact.get('evidence_ids') or not fact.get('as_of'):
            results.append({**base, 'outcome': 'unknown', 'issue': 'missing_fact_value_evidence_or_as_of'})
            continue
        base['evidence_ids'] = fact['evidence_ids']
        base['as_of'] = fact['as_of']
        base['actual_value'] = fact['value']
        try:
            value_type = rule['value_type']
            actual = fact['value']
            expected = rule.get('threshold')
            if value_type == 'number':
                actual = decimal_value(actual)
                if rule['operator'] in {'in', 'not_in'}:
                    if not isinstance(expected, list):
                        raise ValueError('Membership threshold must be an array.')
                    expected = [decimal_value(v) for v in expected]
                else:
                    expected = decimal_value(expected)
            elif value_type == 'string':
                if not isinstance(actual, str):
                    raise ValueError('Expected a string fact.')
                if rule['operator'] in NUMERIC_OPERATORS:
                    raise ValueError('Ordering operators require value_type number.')
                if rule['operator'] in {'in', 'not_in'}:
                    if not isinstance(expected, list) or not all(isinstance(v, str) for v in expected):
                        raise ValueError('String membership threshold must be an array of strings.')
                elif not isinstance(expected, str):
                    raise ValueError('Expected a string threshold.')
            else:
                if not isinstance(actual, bool):
                    raise ValueError('Expected a Boolean fact.')
                if rule['operator'] not in {'==', '!='} or not isinstance(expected, bool):
                    raise ValueError('Boolean rules support only == or != with a Boolean threshold.')
            op = rule['operator']
            passed = {
                '<': lambda: actual < expected,
                '<=': lambda: actual <= expected,
                '>': lambda: actual > expected,
                '>=': lambda: actual >= expected,
                '==': lambda: actual == expected,
                '!=': lambda: actual != expected,
                'in': lambda: actual in expected,
                'not_in': lambda: actual not in expected
            }[op]()
            results.append({**base, 'outcome': 'pass' if passed else rule['on_false'],
                            'evaluation': 'condition_met' if passed else 'condition_not_met'})
        except (InvalidOperation, TypeError, ValueError) as exc:
            results.append({**base, 'outcome': 'unknown', 'issue': str(exc)})
    counts = {status: sum(r['outcome'] == status for r in results)
              for status in ['pass', 'warning', 'fail', 'review_required', 'unknown', 'not_applicable']}
    return {
        'case_id': payload.get('case_id'),
        'case_version': payload.get('case_version'),
        'evaluated_at': payload.get('evaluated_at'),
        'policy_pack': pack,
        'results': results,
        'summary': counts,
        'status': 'complete' if all(r['outcome'] in {'pass', 'not_applicable'} for r in results) else 'review_required',
        'decision_boundary': 'Rule arithmetic only; no credit, legal, sanctions, AML, exception, or approval decision.'
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 evaluate_credit_policy.py input.json [output.json]')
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
