#!/usr/bin/env python3
"""Validate structural controls in a corporate-credit case packet.

Supports contract 1.0 with a migration warning and 1.1 with references for
extraction, policy, model, monitoring, and portfolio controls. This validator
checks completeness and internal consistency only; it does not establish legal,
regulatory, credit, accounting, model-validation, or approval compliance.
"""

import json
import re
import sys
from pathlib import Path

REQUIRED_CASE_FIELDS = [
    'contract_version', 'case_id', 'case_version', 'case_type', 'lifecycle_stage',
    'purpose', 'jurisdictions', 'borrower_party_id', 'owner', 'template_id',
    'template_version', 'policy_version', 'evidence_cutoff', 'as_of',
    'data_classification', 'permitted_purposes', 'retention_class',
    'source_register', 'evidence_register', 'open_issues', 'exceptions',
    'gate_results', 'handoffs', 'decisions'
]
V11_FIELDS = [
    'extraction_packets', 'policy_evaluations', 'model_references',
    'monitoring_coverage', 'portfolio_snapshot_ids'
]
OPTIONALLY_EMPTY = {
    'group_id', 'cif_id', 'independent_reviewer', 'source_register',
    'evidence_register', 'open_issues', 'exceptions', 'gate_results',
    'handoffs', 'decisions', *V11_FIELDS
}
GATE_STATUSES = {
    'pass', 'pass_with_approved_exception', 'return_for_evidence',
    'blocked', 'not_applicable'
}
EVIDENCE_REQUIRED = [
    'evidence_id', 'source_class', 'source_name', 'source_locator',
    'retrieved_at', 'assertion_class', 'usage_right_status'
]
HANDOFF_REQUIRED = [
    'from_skill', 'to_skill', 'case_id', 'case_version', 'created_at',
    'evidence_ids', 'open_issues', 'undecided', 'entry_gate_status'
]
DECISION_REQUIRED = [
    'decision', 'decided_by', 'authority', 'decided_at', 'case_version'
]
DECISIONS = {
    'approved', 'approved_with_conditions', 'declined', 'returned',
    'escalated', 'withdrawn', 'closed'
}
MODEL_VALIDATION_STATUSES = {'approved', 'conditionally_approved', 'not_validated', 'suspended', 'retired'}


def is_missing(value):
    return value is None or value == '' or value == [] or value == {}


def validate(packet):
    errors = []
    warnings = []

    def error(code, path, detail):
        errors.append({'severity': 'error', 'code': code, 'path': path, 'detail': detail})

    def warning(code, path, detail):
        warnings.append({'severity': 'warning', 'code': code, 'path': path, 'detail': detail})

    for field in REQUIRED_CASE_FIELDS:
        if field not in packet:
            error('missing_field', field, 'Required case-packet field is absent.')
        elif is_missing(packet[field]) and field not in OPTIONALLY_EMPTY:
            error('empty_field', field, 'Use an explicit value or documented unknown status.')

    contract_version = packet.get('contract_version')
    if contract_version not in {'1.0', '1.1'}:
        error('unsupported_contract_version', 'contract_version', 'Supported versions are 1.0 and 1.1.')
    elif contract_version == '1.0':
        warning('legacy_contract_version', 'contract_version',
                'Version 1.0 is accepted for migration; upgrade to 1.1 to carry enhanced control references.')
    elif contract_version == '1.1':
        for field in V11_FIELDS:
            if field not in packet:
                error('missing_v11_field', field, 'Contract 1.1 requires this field; an empty array/object is permitted.')
        for field in ['extraction_packets', 'policy_evaluations', 'model_references', 'portfolio_snapshot_ids']:
            if field in packet and not isinstance(packet[field], list):
                error('invalid_control_reference_list', field, 'This field must be an array.')
        if 'monitoring_coverage' in packet and not isinstance(packet['monitoring_coverage'], dict):
            error('invalid_monitoring_coverage', 'monitoring_coverage', 'Monitoring coverage must be an object.')

    for gate, result in packet.get('gate_results', {}).items():
        status = result.get('status') if isinstance(result, dict) else result
        if status not in GATE_STATUSES:
            error('invalid_gate_status', f'gate_results.{gate}',
                  f'Expected one of {sorted(GATE_STATUSES)}; got {status!r}.')
        if status == 'pass_with_approved_exception':
            exception_ids = result.get('exception_ids', []) if isinstance(result, dict) else []
            if not exception_ids:
                error('missing_exception_link', f'gate_results.{gate}',
                      'Approved-exception gate status requires exception_ids.')

    evidence_ids = set()
    for index, evidence in enumerate(packet.get('evidence_register', [])):
        path = f'evidence_register[{index}]'
        if not isinstance(evidence, dict):
            error('invalid_evidence', path, 'Evidence entry must be an object.')
            continue
        evidence_id = evidence.get('evidence_id')
        if evidence_id in evidence_ids:
            error('duplicate_evidence_id', f'{path}.evidence_id', 'Evidence IDs must be unique within the packet.')
        if evidence_id:
            evidence_ids.add(evidence_id)
        for field in EVIDENCE_REQUIRED:
            if is_missing(evidence.get(field)):
                error('incomplete_evidence', f'{path}.{field}', 'Required evidence metadata is missing.')
        if evidence.get('assertion_class') not in {
            'fact', 'derived_value', 'external_estimate', 'human_assessment', 'ai_draft'
        }:
            error('invalid_assertion_class', f'{path}.assertion_class',
                  'Use the shared evidence classification vocabulary.')

    for index, extraction in enumerate(packet.get('extraction_packets', [])):
        path = f'extraction_packets[{index}]'
        if not isinstance(extraction, dict):
            error('invalid_extraction_reference', path, 'Extraction references must be objects.')
            continue
        for field in ['document_id', 'sha256', 'validation_status']:
            if is_missing(extraction.get(field)):
                error('incomplete_extraction_reference', f'{path}.{field}', 'Extraction reference metadata is required.')
        if extraction.get('sha256') and not re.fullmatch(r'[0-9a-fA-F]{64}', str(extraction['sha256'])):
            error('invalid_extraction_hash', f'{path}.sha256', 'Expected a 64-character hexadecimal document hash.')

    for index, evaluation in enumerate(packet.get('policy_evaluations', [])):
        path = f'policy_evaluations[{index}]'
        if not isinstance(evaluation, dict):
            error('invalid_policy_reference', path, 'Policy evaluation references must be objects.')
            continue
        for field in ['policy_pack_id', 'policy_pack_version', 'result_reference']:
            if is_missing(evaluation.get(field)):
                error('incomplete_policy_reference', f'{path}.{field}', 'Policy result lineage is required.')

    for index, model in enumerate(packet.get('model_references', [])):
        path = f'model_references[{index}]'
        if not isinstance(model, dict):
            error('invalid_model_reference', path, 'Model references must be objects.')
            continue
        for field in ['model_id', 'model_version', 'validation_status', 'use_status']:
            if is_missing(model.get(field)):
                error('incomplete_model_reference', f'{path}.{field}', 'Model identity, validation, and use status are required.')
        if model.get('validation_status') not in MODEL_VALIDATION_STATUSES:
            error('invalid_model_validation_status', f'{path}.validation_status',
                  f'Expected one of {sorted(MODEL_VALIDATION_STATUSES)}.')
        if model.get('use_status') == 'relied_upon':
            if model.get('validation_status') not in {'approved', 'conditionally_approved'} or not model.get('approved_by'):
                error('unapproved_model_reliance', path,
                      'Reliance requires approved/conditionally approved validation status and the recorded approver.')

    exception_ids = set()
    for index, exception in enumerate(packet.get('exceptions', [])):
        path = f'exceptions[{index}]'
        if not isinstance(exception, dict):
            error('invalid_exception', path, 'Exception entry must be an object.')
            continue
        exception_id = exception.get('exception_id')
        if exception_id:
            exception_ids.add(exception_id)
        for field in ['exception_id', 'rule', 'rationale', 'owner', 'approver',
                      'approved_at', 'expiry', 'status']:
            if is_missing(exception.get(field)):
                error('incomplete_exception', f'{path}.{field}',
                      'Exceptions require explicit rule, authority, and lifecycle metadata.')

    for gate, result in packet.get('gate_results', {}).items():
        if isinstance(result, dict):
            for exception_id in result.get('exception_ids', []):
                if exception_id not in exception_ids:
                    error('orphan_exception_link', f'gate_results.{gate}.exception_ids',
                          f'Exception {exception_id!r} is not registered.')

    for index, handoff in enumerate(packet.get('handoffs', [])):
        path = f'handoffs[{index}]'
        if not isinstance(handoff, dict):
            error('invalid_handoff', path, 'Handoff entry must be an object.')
            continue
        for field in HANDOFF_REQUIRED:
            if field not in handoff:
                error('incomplete_handoff', f'{path}.{field}', 'Required handoff field is absent.')
        if handoff.get('case_id') != packet.get('case_id'):
            error('handoff_case_mismatch', f'{path}.case_id', 'Handoff must reference the packet case_id.')
        if handoff.get('case_version') != packet.get('case_version'):
            error('handoff_version_mismatch', f'{path}.case_version',
                  'Handoff must reference the packet case_version.')
        if handoff.get('entry_gate_status') not in GATE_STATUSES:
            error('invalid_handoff_gate_status', f'{path}.entry_gate_status', 'Use the shared gate-status vocabulary.')
        for evidence_id in handoff.get('evidence_ids', []):
            if evidence_id not in evidence_ids:
                error('orphan_handoff_evidence', f'{path}.evidence_ids',
                      f'Evidence {evidence_id!r} is not registered in this packet.')

    for index, decision in enumerate(packet.get('decisions', [])):
        path = f'decisions[{index}]'
        if not isinstance(decision, dict):
            error('invalid_decision', path, 'Decision entry must be an object.')
            continue
        for field in DECISION_REQUIRED:
            if is_missing(decision.get(field)):
                error('incomplete_decision', f'{path}.{field}',
                      'A decision must come from an authorized human/system record.')
        if decision.get('decision') not in DECISIONS:
            error('invalid_decision_value', f'{path}.decision',
                  f'Expected one of {sorted(DECISIONS)}.')
        if decision.get('case_version') != packet.get('case_version'):
            warning('decision_version_mismatch', f'{path}.case_version',
                    'Decision references another version; confirm the active approved baseline.')

    return {
        'valid': not errors,
        'contract_version': contract_version,
        'validation_scope': 'Structural controls only; not a credit, legal, regulatory, model-validation, or approval decision.',
        'error_count': len(errors),
        'warning_count': len(warnings),
        'issues': errors + warnings
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 validate_case_packet.py input.json [output.json]')
        return 2
    try:
        packet = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
        if not isinstance(packet, dict):
            raise ValueError('Top-level JSON value must be an object.')
        result = validate(packet)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({'valid': False, 'error': str(exc)}, indent=2))
        return 2
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if len(sys.argv) == 3:
        Path(sys.argv[2]).write_text(rendered, encoding='utf-8')
    else:
        print(rendered, end='')
    return 0 if result['valid'] else 1


if __name__ == '__main__':
    sys.exit(main())
