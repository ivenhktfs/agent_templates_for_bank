#!/usr/bin/env python3
"""Validate provenance and human-review metadata in an extraction packet."""

import json
import re
import sys
from pathlib import Path

REQUIRED_PACKET = [
    'packet_version', 'case_id', 'case_version', 'document_id',
    'document_version', 'sha256', 'source_evidence_id', 'document_type',
    'language', 'page_count', 'usage_right_status', 'processing_location',
    'extractor', 'fields'
]
REQUIRED_FIELD = [
    'field_id', 'source_text', 'source_value', 'page', 'locator',
    'material', 'verification_status'
]
VERIFICATION = {'verified', 'rejected', 'pending', 'not_applicable'}


def missing(value):
    return value is None or value == '' or value == [] or value == {}


def validate(packet):
    errors = []

    def error(code, path, detail):
        errors.append({'code': code, 'path': path, 'detail': detail})

    if not isinstance(packet, dict):
        raise ValueError('Top-level JSON value must be an object.')
    for key in REQUIRED_PACKET:
        if key not in packet or missing(packet.get(key)) and key not in {'fields'}:
            error('missing_packet_field', key, 'Required packet metadata is absent or empty.')
    if not re.fullmatch(r'[0-9a-fA-F]{64}', str(packet.get('sha256', ''))):
        error('invalid_sha256', 'sha256', 'Provide the 64-character hexadecimal source-document hash.')
    page_count = packet.get('page_count')
    if isinstance(page_count, bool) or not isinstance(page_count, int) or page_count < 1:
        error('invalid_page_count', 'page_count', 'Page count must be a positive integer.')
        page_count = None
    extractor = packet.get('extractor')
    if not isinstance(extractor, dict) or any(missing(extractor.get(k)) for k in ['name', 'version']):
        error('incomplete_extractor', 'extractor', 'Extractor name and version are required.')
    fields = packet.get('fields')
    if not isinstance(fields, list):
        error('invalid_fields', 'fields', 'Fields must be an array.')
        fields = []
    seen = set()
    for index, field in enumerate(fields):
        path = f'fields[{index}]'
        if not isinstance(field, dict):
            error('invalid_field', path, 'Field entry must be an object.')
            continue
        for key in REQUIRED_FIELD:
            if key not in field:
                error('missing_field_metadata', f'{path}.{key}', 'Required field metadata is absent.')
        field_id = field.get('field_id')
        if missing(field_id):
            error('missing_field_id', f'{path}.field_id', 'A stable field ID is required.')
        elif field_id in seen:
            error('duplicate_field_id', f'{path}.field_id', 'Field IDs must be unique.')
        seen.add(field_id)
        page = field.get('page')
        if isinstance(page, bool) or not isinstance(page, int) or page < 1 or (page_count and page > page_count):
            error('invalid_page', f'{path}.page', 'Page must be within the registered document page range.')
        locator = field.get('locator')
        if missing(locator) or not isinstance(locator, (str, dict)):
            error('invalid_locator', f'{path}.locator', 'Provide a precise cell, clause, paragraph, or bounding-box locator.')
        confidence = field.get('confidence')
        if confidence is not None:
            try:
                number = float(confidence)
                if not 0 <= number <= 1:
                    raise ValueError
            except (TypeError, ValueError):
                error('invalid_confidence', f'{path}.confidence', 'Confidence must be between 0 and 1 when supplied.')
        status = field.get('verification_status')
        if status not in VERIFICATION:
            error('invalid_verification_status', f'{path}.verification_status', f'Expected one of {sorted(VERIFICATION)}.')
        if field.get('material') is True:
            if status != 'verified':
                error('material_field_not_verified', f'{path}.verification_status', 'Material fields require verified source comparison before handoff.')
            for key in ['reviewer', 'reviewed_at']:
                if missing(field.get(key)):
                    error('missing_material_review', f'{path}.{key}', 'Material verification requires a named reviewer and timestamp.')
    return {
        'valid': not errors,
        'validation_scope': 'Packet provenance and review metadata only; extraction accuracy is not independently verified.',
        'document_id': packet.get('document_id'),
        'field_count': len(fields),
        'error_count': len(errors),
        'issues': errors
    }


def main():
    if len(sys.argv) not in (2, 3):
        print('Usage: python3 validate_extraction_packet.py input.json [output.json]')
        return 2
    try:
        packet = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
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
