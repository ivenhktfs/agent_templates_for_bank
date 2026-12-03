# Monitoring and early-warning signal catalogue

Configure exact thresholds, frequencies, materiality, severity, cure, escalation, and suppression rules from Bank policy. This catalogue defines evidence types, not universal triggers.

## Obligation monitoring

- Limits, outstandings, utilization, excesses, arrears, missed principal/interest, broken repayment patterns, and unusual account conduct.
- Financial and non-financial covenants, reporting undertakings, CP/CS, information due dates, use-of-proceeds and fund-flow checks.
- Collateral value/coverage, security perfection/registration renewal, title, custody, insurance, revaluation, top-up, and release conditions.
- Guarantee expiry, scope changes, guarantor deterioration, disputes, authority/revocation issues, and required support actions.

## Financial and business signals

- Material revenue/margin/cash-flow deterioration, leverage or liquidity movement, working-capital stress, unexpected debt, asset disposals, and qualified/modified audit information.
- Loss of major customers/suppliers, abnormal concentrations, production interruption, key-license issues, material investment or related-party flows, and refinancing concentration.
- Compare to prior approved baseline and seasonality; require source and period comparability before calculating changes.

## Entity, conduct, and external events

- Ownership/controller, legal representative, director, authorized-signatory, group structure, or control changes.
- Litigation, enforcement, penalties, license/regulatory action, insolvency/winding-up records, fraud allegations, corrections, and closure/outcomes.
- Country/transfer restrictions, sanctions/compliance system alerts handled only by authorized functions, physical/transition climate events, and market disruption.
- DID/VC expiry/status changes, issuer/key compromise, schema/trust changes, wallet outages, or representative revocation only where relevant to relied-upon claims.

## Alert record

For each alert capture `alert_id`, case/party/facility, event type, source evidence IDs, event/publication/retrieval time, status (`alleged`, `confirmed`, `resolved`, `disputed`, `unknown`), affected obligation/exposure, deterministic test result where applicable, materiality rationale, owner, due time, actions, escalation, and closure evidence.

## Dispositions

Use `monitor`, `request_evidence`, `open_event_review`, `open_periodic_review`, `escalate_watchlist`, `escalate_workout`, `close_with_evidence`, or `not_relevant`. Only authorized roles may approve waivers, restructures, risk-grade changes, legal default, or exit.

## Covenant extraction and certificate reconciliation

Use `credit-document-intelligence` to extract covenant parties, facility, metric, definition, threshold, operator, test dates, cure, reporting deadline, amendment history, and exact clause locators. Legal/Credit must verify material clauses against executed documents.

Recalculate borrower compliance certificates from reviewed financial inputs using the approved formula version. Reconcile the submitted value, independently calculated value, differences, source periods, units, adjustments, and reviewer. A borrower-stated `compliant` status is evidence to test, not a pass.

The covenant utility accepts reviewed numeric values and thresholds. It returns `pass`, `breach`, or `not_testable`. `breach` means the supplied numeric comparison failed; it does not establish contractual breach, expiry of cure, event of default, waiver, or enforcement rights. Missing evidence, formula manifest, value, or unsupported operator returns `not_testable`.

## Feed and model controls

For every ERP/GL, transaction, collateral, registry, news, credential, or model feed record source owner, expected and actual cadence, last successful timestamp, coverage, schema/version, entity mapping, and failure disposition. Mark stale or partial feeds; never fill a missed test with the previous result.

Prioritize alerts under approved rules using severity, affected exposure, urgency, and data reliability. Record the priority rationale and model/version if used. Monitor false positives/negatives when outcomes are known, duplicates, overrides, time to triage, unclosed material alerts, and data-source outages. Human triage remains mandatory for material action.

## Portfolio boundary

Single-obligor monitoring maintains case-level obligations and alerts. Send compatible approved snapshots to `portfolio-credit-review` for concentration, migration, segmentation, and portfolio scenario analysis; do not treat one account's monitoring coverage as portfolio coverage.
