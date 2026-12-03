# Rule-pack design

## Source and applicability

For each rule, preserve the authoritative policy ID, clause, exact source locator, version, effective dates, owner, and approval. Record whether the source is law/regulation, Bank policy, guidance, or analytical convention. Define applicable jurisdictions, products, customer segments, facility types, and exclusions.

Do not translate broad principles into numeric thresholds unless the Bank has approved that threshold. Route qualitative clauses to human review.

## Supported deterministic facts

The bundled evaluator supports:

- Numeric comparisons: `<`, `<=`, `>`, `>=`, `==`, `!=`.
- String and Boolean equality/inequality.
- Membership: `in` and `not_in` against an explicit list.
- `applicable: false` with a mandatory applicability rationale.

Each fact must be an object containing `value`, `evidence_ids`, and `as_of`. Use decimal strings for exact numeric boundaries. The utility does not fetch data, derive formulas, assess freshness policy, or approve exceptions.

## Outcomes

- `pass`: the applicable rule evaluates true with complete required metadata.
- `warning`: the rule evaluates false and its approved disposition is warning.
- `fail`: the rule evaluates false and its approved disposition is fail.
- `review_required`: the rule evaluates false and its approved disposition is review.
- `unknown`: the fact is absent, malformed, or unsupported.
- `not_applicable`: applicability is explicitly false and evidenced.

The overall result is `review_required` unless every applicable rule passes. It is never a credit decision.

## Exception control

An exception must identify the rule and policy version, case/version, rationale, evidence, owner, authorized approver, approval time, expiry, status, and downstream impact. Do not change the deterministic result; record the approved exception separately and let the lifecycle gate resolve the authorized disposition.

## Release testing

Test each rule at, immediately above, and immediately below numeric boundaries; with missing, stale, wrong-unit, wrong-entity, malformed, and conflicted facts; and with not-applicable scope. Retain expected outputs and independent reviewer sign-off. A policy change creates a new rule-pack version and does not rewrite historical evaluations.
