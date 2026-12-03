---
name: loan-monitoring-ews
description: "Operate ongoing corporate-loan monitoring and early-warning triage across limits, arrears, account conduct, covenants, reporting, collateral, guarantees, insurance, valuations, ownership, representatives, adverse news, DID/VC status, country and climate events. Use for post-disbursement monitoring, covenant testing, limit excesses, stale documents, negative-news alerts, watchlist candidates, waiver tasks, event-driven reviews, and escalation. Do not autonomously waive covenants, change ratings or ECL stage, restructure facilities, or declare default."
---

# Loan Monitoring and Early-Warning Signals

Convert approved terms and current evidence into owned monitoring obligations, deterministic tests, material alerts, and timely review or workout handoffs without silent data gaps.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [ews-catalogue.md](references/ews-catalogue.md) for the detailed domain checklist and decision rules.
- Start covenant tests from [the covenant-test template](assets/covenant-test-pack.template.json) and run `python3 scripts/covenant_evaluator.py input.json [output.json]`; arithmetic breach status is not a legal default or waiver decision.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Approved terms and activated obligation register
- Current limits, outstandings, repayment, account-conduct, collateral, covenant, and financial data
- OSINT/adverse-event updates, KYB/DD changes, and credential status events where relied upon
- Bank monitoring, materiality, escalation, waiver, EWS, and watchlist rules

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and EWS catalogue. Reconcile every approved facility, covenant, CP/CS, reporting, collateral, guarantee, insurance, valuation, review, and fund-flow obligation to an owned monitoring record.
2. Validate source freshness, as-of time, completeness, entity/facility mapping, currency/unit, and formula version before testing. Record actual feed cadence, last successful run, and coverage; “continuous” must not imply unsupported real-time access. Mark unavailable data and missed reporting explicitly.
3. Test limits, arrears, repayment, account conduct, utilization, covenant metrics, collateral coverage, valuation/insurance expiry, guarantee conditions, and document obligations using approved deterministic rules. Use `credit-document-intelligence` for verified covenant/certificate extraction, reconcile borrower submissions to independent financial calculations, and route ERP/GL-derived values through `financial-spreading-analysis`.
4. Monitor relevant business, industry, management, ownership, representative, litigation, regulatory, country/transfer, climate, and negative-news events. Use the OSINT skill for material unverified research rather than expanding alerts into unsupported conclusions.
5. Where DID/VC evidence supported reliance, track credential/status freshness, expiry/revocation, issuer/key/trust/schema changes, and representative revocation. Trigger only the affected claim review; do not assume the company has failed merely because a service is unavailable.
6. Deduplicate and correlate alerts by party, facility, event, and evidence. Prioritize using approved severity, exposure, urgency, and data-reliability rules. Any ML ranking, survival model, anomaly score, or reason code requires `credit-model-governance`; retain suppressed/merged alert lineage and human triage.
7. For each material signal, record evidence, affected exposure/terms, current status, potential credit impact, contrary evidence, interim controls, owner, due date, and escalation. Do not diagnose default from a single headline.
8. Track actions, evidence submissions, cure periods, waivers/deferrals, and exception expiry through authorized workflows. Never waive or extend silently.
9. Open a periodic or event-driven review when policy triggers are met, or hand urgent/material deterioration to `credit-workout-exit`. Close alerts only with documented resolution evidence and reviewer action.
10. Reconcile monitoring records to loan-administration, collateral, ECM, and case systems; report overdue and unknown-status items rather than dropping them.

## Non-delegable controls

- No autonomous waiver, rating change, ECL staging, default declaration, facility amendment, or customer communication.
- An unavailable feed or credential status service is an operational exception, not a pass or proof of borrower failure.
- Do not mix alleged, confirmed, resolved, and historical events; preserve event status and subsequent correction.
- Avoid alert flooding: correlate duplicates but never suppress distinct unresolved material evidence. Monitor override rates, stale tests, missed reports, and unreviewed model alerts.
- Keep single-obligor surveillance separate from portfolio coverage; send compatible snapshots to `portfolio-credit-review`.

## Required outputs

- Reconciled obligation and test-result register
- Deduplicated EWS/event alerts with evidence and materiality
- Owned actions, escalation, waiver/deferral, and expiry records
- Periodic/event-review or workout handoff
- Data-quality, overdue, unknown-status, and monitoring-coverage report

## Handoff

Open `periodic-credit-review` for scheduled or material reassessment, `credit-workout-exit` for authorized watchlist/problem-loan handling, `portfolio-credit-review` for cross-obligor aggregation, `credit-model-governance` for model/drift concerns, and targeted OSINT/DD/financial skills for evidence refresh. Return monitoring closure evidence to the approved case record.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
