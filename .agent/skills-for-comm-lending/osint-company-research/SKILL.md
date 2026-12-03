---
name: osint-company-research
description: "Conduct evidence-bound company and group research using OSINT and approved public or licensed sources for corporate lending. Use for borrower, guarantor, related-entity, management, business, industry, adverse-news, litigation, regulatory, registry/filing, multilingual, advanced-search, source-pivot, domain/infrastructure, historical-web, procurement, employment, social or geospatial research. Preserve query coverage, entity resolution, and source rights. Do not treat OSINT as completed KYC, sanctions screening, legal verification, or proof of creditworthiness."
---

# OSINT Company Research for Corporate Lending

Produce a reproducible, source-cited company research pack that separates authoritative records, credible reporting, allegations, analyst inference, and unresolved evidence gaps.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [source-playbook.md](references/source-playbook.md) for the detailed domain checklist and decision rules.
- Start query and pivot logs from [the research-pivot template](assets/research-pivot.template.json).
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Approved research purpose and case/party identifiers
- Company legal names, aliases, registration identifiers, jurisdictions, and prior research
- Approved source and licensing register
- Research cutoff, languages, materiality, and freshness requirements

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and source playbook. Define research questions tied to credit purpose: identity, business, ownership leads, management, operations, financial context, industry, dependencies, legal/regulatory events, and adverse developments.
2. Resolve the exact entity before broad searching using registration identifiers, legal names in original languages, former names, addresses, listing codes, and approved internal records. Maintain separate candidate entities until corroborated.
3. Create a query plan covering official registries/filings first, then company disclosures, regulators/courts where accessible, licensed data, credible news, industry sources, and general web results. Include Chinese and English variants where relevant.
4. Use documented exact-phrase, site, file-type, exclusion, date, identifier, and language operators. Record the actual query and source-specific behavior; do not assume every operator is supported.
5. Pivot only from captured evidence attributes such as an address, domain, officer, registration identifier, filing, or counterparty. Log the source evidence ID, hypothesis, new query, result, and match disposition; a shared attribute alone does not prove a relationship.
6. Log each query, source, timestamp, coverage period, filters, and result status. Respect source terms and access restrictions; never evade controls.
7. Capture immutable evidence records with precise locators. Distinguish publication date, event date, effective date, and retrieval date.
8. Corroborate material claims with independent or authoritative sources. Label self-reported company statements and single-source allegations. Preserve contradictory and exculpatory evidence.
9. Assess adverse-news relevance by entity match, subject role, event status, source reliability, date, materiality, and subsequent developments. Use “no relevant result identified within the recorded scope,” never “no adverse news exists.”
10. Build the business and industry picture from relevant operational, procurement, employment, digital, geospatial, customer/supplier, concentration, competitive, country/transfer, and climate indicators. Separate observation from inference.
11. Identify ownership/controller leads for the dedicated due-diligence skill rather than declaring UBO or connectedness from web results.
12. Complete the research template, run citation and entity-match checks, list missing/inaccessible evidence, and hand off material changes or triggers.

## Non-delegable controls

- Do not collect irrelevant sensitive personal information or use covert/deceptive access methods.
- Do not convert search ranking, social engagement, or AI summaries into factual evidence.
- Treat Wikipedia, blogs, forums, reposts, and aggregators only as leads unless their underlying source is captured.
- Do not make suspicious-activity reporting decisions or include restricted investigation content in general research.
- Do not access compromised credentials, dark-web markets, or restricted leaked content without explicit authorization and lawful safe-handling procedures; never use discovered credentials to test access.

## Required outputs

- Entity-resolution record and alias table
- Source/query/pivot register including negative searches, hypotheses, and failures
- Cited company, group, management, digital-footprint, business, industry, and event findings
- Adverse-development relevance assessment with contrary updates
- Research gaps, credit-relevant observations, and monitoring candidates

## Handoff

Send ownership/controller leads to `ownership-controller-due-diligence`, onboarding facts to `corporate-onboarding-kyb`, business/industry context to financial and credit skills, and new material events to `loan-monitoring-ews` or `periodic-credit-review`.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
