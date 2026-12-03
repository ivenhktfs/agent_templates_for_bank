#!/usr/bin/env python3
"""Trace quantified ownership paths; never infer UBO or legal control."""

import json
import sys
from decimal import Decimal, InvalidOperation, getcontext
from pathlib import Path

getcontext().prec = 34


def decimal_value(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise InvalidOperation('Percentage must be numeric or null.')
    result = Decimal(str(value))
    if not result.is_finite() or result <= 0 or result > 100:
        raise InvalidOperation('Percentage must be greater than 0 and at most 100.')
    return result


def fmt(value):
    text = format(value, 'f')
    return text.rstrip('0').rstrip('.') if '.' in text else text


def canonical_cycle(cycle):
    core = cycle[:-1]
    rotations = [tuple(core[i:] + core[:i]) for i in range(len(core))]
    return min(rotations)


def analyze(payload):
    if not isinstance(payload, dict):
        raise ValueError('Top-level JSON value must be an object.')
    target = payload.get('target_entity_id')
    edges = payload.get('edges')
    if not target or not isinstance(edges, list) or not edges:
        raise ValueError('target_entity_id and a non-empty edges array are required.')
    max_depth = payload.get('max_depth', 10)
    max_paths = payload.get('max_paths', 1000)
    if isinstance(max_depth, bool) or not isinstance(max_depth, int) or not 1 <= max_depth <= 50:
        raise ValueError('max_depth must be an integer from 1 to 50.')
    if isinstance(max_paths, bool) or not isinstance(max_paths, int) or not 1 <= max_paths <= 10000:
        raise ValueError('max_paths must be an integer from 1 to 10000.')
    adjacency = {}
    issues = []
    normalized = []
    for index, edge in enumerate(edges):
        path = f'edges[{index}]'
        if not isinstance(edge, dict):
            raise ValueError(f'{path} must be an object.')
        holder, owned = edge.get('holder_id'), edge.get('owned_entity_id')
        if not holder or not owned or holder == owned:
            issues.append({'code': 'invalid_edge', 'path': path, 'detail': 'Distinct holder_id and owned_entity_id are required.'})
            continue
        if edge.get('relation_type', 'ownership') != 'ownership':
            issues.append({'code': 'unsupported_relation', 'path': path, 'detail': 'Only ownership edges are calculated; control requires separate analysis.'})
            continue
        evidence = edge.get('evidence_ids')
        if not isinstance(evidence, list) or not evidence:
            issues.append({'code': 'missing_evidence', 'path': path, 'detail': 'Each ownership edge requires evidence_ids.'})
        percentage = None
        if edge.get('percentage') is not None:
            try:
                percentage = decimal_value(edge['percentage'])
            except InvalidOperation as exc:
                issues.append({'code': 'invalid_percentage', 'path': path, 'detail': str(exc)})
        item = {**edge, 'holder_id': holder, 'owned_entity_id': owned,
                'evidence_ids': evidence if isinstance(evidence, list) else [],
                'parsed_percentage': percentage, 'source_index': index}
        normalized.append(item)
        adjacency.setdefault(holder, []).append(item)
    cycles = set()

    def detect(node, visited, stack):
        visited.add(node)
        stack.append(node)
        for edge in adjacency.get(node, []):
            nxt = edge['owned_entity_id']
            if nxt not in visited:
                detect(nxt, visited, stack)
            elif nxt in stack:
                start = stack.index(nxt)
                cycles.add(canonical_cycle(stack[start:] + [nxt]))
        stack.pop()

    visited = set()
    for node in list(adjacency) + [e['owned_entity_id'] for e in normalized]:
        if node not in visited:
            detect(node, visited, [])
    paths = []
    truncated = False

    def walk(node, chain, percentages, evidence, nodes):
        nonlocal truncated
        if len(paths) >= max_paths:
            truncated = True
            return
        for edge in adjacency.get(node, []):
            nxt = edge['owned_entity_id']
            if nxt in nodes:
                continue
            next_chain = chain + [edge]
            next_nodes = nodes + [nxt]
            next_evidence = list(dict.fromkeys(evidence + edge['evidence_ids']))
            next_percentages = percentages + [edge['parsed_percentage']]
            if nxt == target:
                quantified = all(v is not None for v in next_percentages)
                product = None
                expression = None
                if quantified:
                    product = next_percentages[0]
                    for value in next_percentages[1:]:
                        product = product * value / Decimal('100')
                    expression = ' × '.join(fmt(v) + '%' for v in next_percentages)
                    if len(next_percentages) > 1:
                        expression += ' ÷ ' + ' ÷ '.join(['100'] * (len(next_percentages) - 1))
                        expression += ' = ' + fmt(product) + '%'
                paths.append({
                    'candidate_holder_id': next_chain[0]['holder_id'],
                    'path_type': 'direct' if len(next_chain) == 1 else 'indirect',
                    'ownership_path': next_nodes,
                    'path_percentage': fmt(product) if product is not None else None,
                    'percentage_calculation': expression,
                    'quantification_status': 'quantified' if quantified else 'unquantified',
                    'edge_source_indices': [e['source_index'] for e in next_chain],
                    'evidence_ids': next_evidence,
                    'review_note': 'Path arithmetic only; not a UBO, control, connected-party, or legal determination.'
                })
            elif len(next_chain) < max_depth:
                walk(nxt, next_chain, next_percentages, next_evidence, next_nodes)

    for holder in sorted(adjacency):
        if holder != target:
            walk(holder, [], [], [], [holder])
    if truncated:
        issues.append({'code': 'path_limit_reached', 'path': 'edges', 'detail': 'Output truncated at max_paths; expand controlled analysis.'})
    if cycles:
        issues.append({'code': 'circular_ownership_detected', 'path': 'edges', 'detail': 'Circular holdings require manual reconciliation; paths are not aggregated.'})
    if any(p['quantification_status'] == 'unquantified' for p in paths):
        issues.append({'code': 'unquantified_paths', 'path': 'edges', 'detail': 'Some paths lack a valid percentage and require evidence.'})
    return {
        'case_id': payload.get('case_id'),
        'target_entity_id': target,
        'paths': paths,
        'circular_chains': [list(c) + [c[0]] for c in sorted(cycles)],
        'issues': issues,
        'status': 'review_required' if issues or not paths else 'complete',
        'aggregation_prohibited': 'Do not sum paths automatically: overlapping or circular interests may double-count economic ownership.'
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 ownership_graph.py input.json [output.json]')
        return 2
    try:
        payload = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        output = analyze(payload)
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
