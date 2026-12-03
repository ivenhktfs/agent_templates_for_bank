#!/usr/bin/env python3
"""Compare explicitly configured workout cash flows and legal-reviewed waterfalls."""

import json
import sys
from decimal import Decimal, InvalidOperation, getcontext
from pathlib import Path

getcontext().prec = 34


def decimal_value(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvalidOperation('Expected a JSON number or decimal string.')
    result = Decimal(str(value))
    if not result.is_finite():
        raise InvalidOperation('Numeric values must be finite.')
    return result


def fmt(value):
    text = format(value, 'f')
    return text.rstrip('0').rstrip('.') if '.' in text else text


def calculate(payload):
    if not isinstance(payload, dict):
        raise ValueError('Top-level JSON value must be an object.')
    scenarios = payload.get('scenarios')
    if not payload.get('case_id') or not isinstance(scenarios, list) or not scenarios:
        raise ValueError('case_id and a non-empty scenarios array are required.')
    periods_per_year = payload.get('periods_per_year', 1)
    if isinstance(periods_per_year, bool) or not isinstance(periods_per_year, int) or periods_per_year < 1:
        raise ValueError('periods_per_year must be a positive integer.')
    results = []
    seen = set()
    for index, scenario in enumerate(scenarios):
        path = f'scenarios[{index}]'
        if not isinstance(scenario, dict):
            raise ValueError(f'{path} must be an object.')
        for key in ['scenario_id', 'annual_discount_rate', 'cash_flows', 'assumptions', 'evidence_ids']:
            if key not in scenario or scenario[key] in (None, '', []):
                raise ValueError(f'{path}.{key} is required.')
        scenario_id = scenario['scenario_id']
        if scenario_id in seen:
            raise ValueError(f'Duplicate scenario_id: {scenario_id}')
        seen.add(scenario_id)
        rate = decimal_value(scenario['annual_discount_rate'])
        if rate <= Decimal('-1'):
            raise ValueError(f'{path}.annual_discount_rate must be greater than -1.')
        upfront = decimal_value(scenario.get('upfront_costs', '0'))
        cash_flows = scenario['cash_flows']
        if not isinstance(cash_flows, list):
            raise ValueError(f'{path}.cash_flows must be an array.')
        npv = -upfront
        undiscounted = -upfront
        detail = []
        periods_seen = set()
        for flow_index, flow in enumerate(cash_flows):
            flow_path = f'{path}.cash_flows[{flow_index}]'
            if not isinstance(flow, dict) or 'period' not in flow or 'amount' not in flow:
                raise ValueError(f'{flow_path} requires period and amount.')
            period = flow['period']
            if isinstance(period, bool) or not isinstance(period, int) or period < 0 or period in periods_seen:
                raise ValueError(f'{flow_path}.period must be a unique non-negative integer.')
            periods_seen.add(period)
            amount = decimal_value(flow['amount'])
            time_years = Decimal(period) / Decimal(periods_per_year)
            discount_factor = Decimal('1') / ((Decimal('1') + rate) ** time_years)
            present_value = amount * discount_factor
            npv += present_value
            undiscounted += amount
            detail.append({'period': period, 'time_years': fmt(time_years), 'amount': fmt(amount),
                           'discount_factor': fmt(discount_factor), 'present_value': fmt(present_value),
                           'evidence_ids': flow.get('evidence_ids', [])})
        results.append({
            'scenario_id': scenario_id,
            'description': scenario.get('description'),
            'annual_discount_rate': fmt(rate),
            'periods_per_year': periods_per_year,
            'upfront_costs': fmt(upfront),
            'cash_flows': detail,
            'undiscounted_net_recovery': fmt(undiscounted),
            'net_present_value': fmt(npv),
            'assumptions': scenario['assumptions'],
            'evidence_ids': scenario['evidence_ids'],
            'review_note': 'Deterministic arithmetic only; validate assumptions, timing, costs, rights, taxes, and legal feasibility.'
        })
    baseline_id = payload.get('baseline_scenario_id')
    if baseline_id:
        if baseline_id not in seen:
            raise ValueError('baseline_scenario_id does not match a scenario.')
        baseline = next(r for r in results if r['scenario_id'] == baseline_id)
        baseline_npv = decimal_value(baseline['net_present_value'])
        for result in results:
            result['npv_delta_to_baseline'] = fmt(decimal_value(result['net_present_value']) - baseline_npv)
    waterfall_output = None
    waterfall = payload.get('waterfall')
    if waterfall is not None:
        if not waterfall.get('legal_review_reference'):
            raise ValueError('waterfall.legal_review_reference is required; do not infer legal priority.')
        proceeds = decimal_value(waterfall.get('available_proceeds'))
        if proceeds < 0:
            raise ValueError('waterfall.available_proceeds cannot be negative.')
        claims = waterfall.get('claims')
        if not isinstance(claims, list) or not claims:
            raise ValueError('waterfall.claims must be a non-empty array.')
        ordered = []
        priorities = set()
        for index, claim in enumerate(claims):
            for key in ['claim_id', 'priority_order', 'claim_amount', 'priority_basis', 'evidence_ids']:
                if key not in claim or claim[key] in (None, '', []):
                    raise ValueError(f'waterfall.claims[{index}].{key} is required.')
            priority = claim['priority_order']
            if isinstance(priority, bool) or not isinstance(priority, int) or priority < 1 or priority in priorities:
                raise ValueError('priority_order must be a unique positive integer; same-ranking/pro-rata treatment requires separate Legal-approved logic.')
            priorities.add(priority)
            amount = decimal_value(claim['claim_amount'])
            if amount < 0:
                raise ValueError('claim_amount cannot be negative.')
            ordered.append((priority, claim, amount))
        remaining = proceeds
        allocations = []
        for priority, claim, amount in sorted(ordered, key=lambda item: item[0]):
            allocation = min(remaining, amount)
            remaining -= allocation
            allocations.append({'claim_id': claim['claim_id'], 'priority_order': priority,
                                'claim_amount': fmt(amount), 'allocated': fmt(allocation),
                                'shortfall': fmt(amount - allocation), 'priority_basis': claim['priority_basis'],
                                'evidence_ids': claim['evidence_ids']})
        waterfall_output = {'legal_review_reference': waterfall['legal_review_reference'],
                            'available_proceeds': fmt(proceeds), 'remaining_proceeds': fmt(remaining),
                            'allocations': allocations,
                            'review_note': 'Uses the supplied Legal-reviewed sequence only; not an independent priority opinion.'}
    return {
        'case_id': payload['case_id'],
        'case_version': payload.get('case_version'),
        'currency': payload.get('currency'),
        'scenario_results': results,
        'waterfall': waterfall_output,
        'decision_boundary': 'No optimal-strategy selection, approval, default, settlement, enforcement, write-off, ECL, or release decision.'
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 workout_scenarios.py input.json [output.json]')
        return 2
    try:
        payload = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        output = calculate(payload)
    except (OSError, ValueError, InvalidOperation, json.JSONDecodeError) as exc:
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
