#!/usr/bin/env python3
"""Calculate exposure composition and descriptive concentration metrics."""

import json
import sys
from decimal import Decimal, InvalidOperation, getcontext
from pathlib import Path

getcontext().prec = 34


def decimal_value(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvalidOperation('Expected a JSON number or decimal string.')
    result = Decimal(str(value))
    if not result.is_finite() or result < 0:
        raise InvalidOperation('Base exposure must be finite and non-negative.')
    return result


def fmt(value):
    text = format(value, 'f')
    return text.rstrip('0').rstrip('.') if '.' in text else text


def calculate(payload):
    if not isinstance(payload, dict):
        raise ValueError('Top-level JSON value must be an object.')
    for key in ['portfolio_id', 'snapshot_id', 'as_of', 'exposure_measure', 'base_currency']:
        if not payload.get(key):
            raise ValueError(f'{key} is required.')
    exposures = payload.get('exposures')
    if not isinstance(exposures, list) or not exposures:
        raise ValueError('exposures must be a non-empty array.')
    top_n = payload.get('top_n', 5)
    if isinstance(top_n, bool) or not isinstance(top_n, int) or top_n < 1:
        raise ValueError('top_n must be a positive integer.')
    records = []
    seen = set()
    for index, exposure in enumerate(exposures):
        path = f'exposures[{index}]'
        if not isinstance(exposure, dict):
            raise ValueError(f'{path} must be an object.')
        for key in ['exposure_id', 'obligor_id', 'amount_base', 'evidence_ids']:
            if key not in exposure or exposure[key] in (None, '', []):
                raise ValueError(f'{path}.{key} is required.')
        if exposure['exposure_id'] in seen:
            raise ValueError(f'Duplicate exposure_id: {exposure["exposure_id"]}')
        seen.add(exposure['exposure_id'])
        amount = decimal_value(exposure['amount_base'])
        records.append({**exposure, 'parsed_amount': amount})
    total = sum((r['parsed_amount'] for r in records), Decimal('0'))
    if total == 0:
        raise ValueError('Total base exposure must be greater than zero for concentration shares.')

    def breakdown(key, unknown_label, group_fallback=False):
        grouped = {}
        ungrouped = 0
        for record in records:
            value = record.get(key)
            if group_fallback and not value:
                value = f'UNGROUPED:{record["obligor_id"]}'
                ungrouped += 1
            if not value:
                value = unknown_label
            grouped.setdefault(value, Decimal('0'))
            grouped[value] += record['parsed_amount']
        rows = [{'category': category, 'amount_base': fmt(amount),
                 'share': fmt(amount / total), 'share_percentage': fmt(amount / total * 100)}
                for category, amount in grouped.items()]
        rows.sort(key=lambda row: (-decimal_value(row['amount_base']), row['category']))
        return rows, ungrouped

    groups, ungrouped = breakdown('group_id', 'UNKNOWN_GROUP', True)
    obligors, _ = breakdown('obligor_id', 'UNKNOWN_OBLIGOR')
    sectors, _ = breakdown('sector', 'UNKNOWN_SECTOR')
    geographies, _ = breakdown('geography', 'UNKNOWN_GEOGRAPHY')
    ratings, _ = breakdown('rating', 'UNKNOWN_RATING')
    hhi = sum((decimal_value(row['share']) ** 2 for row in groups), Decimal('0'))
    missing = {key: sum(not r.get(key) for r in records) for key in ['sector', 'geography', 'rating']}
    quality_issues = []
    if ungrouped:
        quality_issues.append({'code': 'ungrouped_obligors', 'count': ungrouped,
                               'detail': 'Fallback groups isolate ungrouped obligors; they do not confirm independence.'})
    for key, count in missing.items():
        if count:
            quality_issues.append({'code': f'missing_{key}', 'count': count,
                                   'detail': f'Unknown {key} values are retained as a separate category.'})
    return {
        'portfolio_id': payload['portfolio_id'],
        'snapshot_id': payload['snapshot_id'],
        'as_of': payload['as_of'],
        'exposure_measure': payload['exposure_measure'],
        'base_currency': payload['base_currency'],
        'record_count': len(records),
        'total_exposure_base': fmt(total),
        'group_concentration': {'hhi': fmt(hhi), 'top_n': groups[:top_n], 'ungrouped_obligor_count': ungrouped},
        'obligor_top_n': obligors[:top_n],
        'by_group': groups,
        'by_sector': sectors,
        'by_geography': geographies,
        'by_rating': ratings,
        'data_quality': {'issues': quality_issues, **missing},
        'status': 'review_required' if quality_issues else 'complete',
        'decision_boundary': 'Descriptive arithmetic only; no RWA, ECL, PD/LGD/EAD, large-exposure, limit, rating, or approval determination.'
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 portfolio_metrics.py input.json [output.json]')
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
