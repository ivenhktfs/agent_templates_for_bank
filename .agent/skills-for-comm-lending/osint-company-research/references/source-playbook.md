# OSINT source and evidence playbook

## Source order

1. **Authoritative entity records:** official company registries, statutory filings, securities-exchange filings, regulator registers, court or official gazette records where lawfully accessible.
2. **Issuer records:** annual/interim reports, announcements, investor presentations, audited statements, prospectuses, and official company sites; label management claims.
3. **Licensed professional sources:** credit, registry, news, litigation, and industry databases covered by the Bank's contracts.
4. **Credible independent media and industry bodies:** identify original reporting, corrections, and subsequent outcomes.
5. **Discovery sources:** search engines, aggregators, forums, social platforms, and general websites; use mainly to locate primary evidence.

Useful Hong Kong starting points include the Companies Registry, HKEX issuer filings, relevant SFC public registers, HKMA materials, Hong Kong e-Legislation, and official judiciary/gazette channels. For Mainland entities, use the currently approved authoritative enterprise registry and relevant official regulator/court channels. Verify the current official domain and permitted access before each use; do not assume coverage or availability.

## Query design

- Record exact legal name, local-script name, English transliterations, former names, brands, stock codes, registration/USCC identifiers, addresses, and known affiliates.
- Combine identifier searches with name searches; name-only searching is insufficient for material identity conclusions.
- Use site-restricted and exact-phrase queries for primary documents. Record date ranges and language variants.
- For adverse events, search event type plus entity and aliases, then open the primary disposition or correction where available.
- Preserve queries that return no results, errors, robots blocks, paywalls, and inaccessible documents with their limitations.

## Evidence assessment

| Dimension | Questions |
|---|---|
| Entity match | Which identifiers and independent attributes connect this record to the case party? |
| Authority | Is the issuer legally/officially authoritative for this specific claim? |
| Timeliness | What are event, publication, effective, status, and retrieval times? |
| Independence | Is the source self-reported, sponsored, aggregated, or independently corroborated? |
| Event status | Allegation, investigation, charge, judgment, settlement, appeal, correction, or closure? |
| Materiality | Could the fact affect repayment, ownership, management, legality, security, reputation, or monitoring? |

## Language and translation

Retain original text and locators. Label machine translation and obtain review for material ambiguous translations. Do not normalize distinct legal terms into apparent equivalents without qualification.

## Research assertions

Use these labels:

- **Documented fact:** directly supported by the cited record.
- **Reported allegation:** attributed to a named source with current status.
- **Derived observation:** transparent comparison or calculation from cited facts.
- **Analyst inference:** reasoning with alternatives and contrary evidence.
- **Unresolved:** missing, inaccessible, conflicted, or entity match not established.

## Advanced discovery and pivoting

Use advanced search as a reproducible discovery method, not as proof of completeness. Record the exact query, engine/source, result count only if meaningfully supplied, filters, language, timestamp, and access outcome. Depending on source support, use exact phrases, `site:`, `filetype:`, exclusions, identifier combinations, and date restrictions. Do not assume that an operator has identical semantics across engines.

Pivot from a captured evidence attribute to a new hypothesis and query. Typical pivots include:

- Legal name, former name, local-script name, registration identifier, stock code, or filing accession/document ID.
- Registered or operating address, phone, email domain, website domain, officer, counterparty, or shared service provider.
- Official registry or filing references, procurement award IDs, court docket numbers, licenses, and permit identifiers.

A shared address, director, domain, IP address, name, or telephone number is not enough to establish common ownership or control. Record alternate explanations and resolve the entity through independent attributes.

## Source-specific discovery aids

Use only sources within the Bank's approved purpose and access rights:

- Corporate registries and listing filings, including jurisdiction-specific registry records and securities filings, for entity and disclosure evidence.
- Aggregator and company-data platforms as indexes or corroboration; trace material claims to original records.
- Court/docket and journalistic datasets for procedural status and investigative leads; distinguish allegations from outcomes.
- Procurement awards, tenders, sanctions/official notices, and permits for business activity or event evidence.
- Job postings, employee-review sites, and business social media for cautious operational leads; do not treat anonymous claims as facts or build irrelevant employee profiles.
- WHOIS/RDAP, DNS, certificate, IP/infrastructure, historical-web, and archive records for digital-footprint leads. Shared hosting and privacy services are common alternate explanations.
- Geospatial imagery/maps and street-level records for presence/activity observations only where lawful and material; record capture date, coordinates/location, resolution, and interpretation limitations.
- Journalistic or lawfully accessible leaked-data indexes as leads only. Follow restricted-content and legal procedures and do not download or redistribute unlawful personal data.

Dark-web research, compromised credentials, and restricted leaked content are not standard OSINT steps. They require explicit Bank authorization, lawful basis, safe handling, and authorized specialist involvement. Never use discovered passwords or tokens to access systems.

## Adverse-media research

Build queries around entity plus role plus event type, in relevant languages. Record whether the case party is accused, investigated, charged, convicted, plaintiff, defendant, witness, creditor, mentioned third party, or only a same-name candidate. Capture procedural status, correction, appeal, settlement, acquittal, dismissal, and closure where available. Sanctions/PEP matches from public tools are leads for the Bank's authorized screening systems, not autonomous clearances or suspicious-activity decisions.
