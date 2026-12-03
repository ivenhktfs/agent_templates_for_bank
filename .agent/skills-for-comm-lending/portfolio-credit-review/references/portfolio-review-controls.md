# Portfolio review controls

## Snapshot and reconciliation

Define portfolio ID, as-of timestamp, exposure measure, base currency, source systems, inclusion/exclusion rules, and prior snapshot. Reconcile record counts and totals to authoritative exposure records. Retain unknowns, zero exposures where required, and rejected/duplicate records in a reconciliation log.

Every exposure requires an obligor, exposure ID, base amount, currency/exposure basis, and evidence reference. Grouping must use the approved connected-party/group hierarchy. If grouping is unconfirmed, mark it and avoid an unsupported independence assumption.

## Deterministic metrics

The bundled utility calculates:

- Total exposure and record count.
- Exposure by connected group, sector, geography, and rating.
- Group and obligor shares and top-N concentrations.
- Group-level Herfindahl-Hirschman Index (HHI), calculated as the sum of squared exposure shares.

HHI is a descriptive concentration statistic, not a regulatory-limit test. Interpretation requires the exact exposure measure, perimeter, grouping quality, and Bank-approved thresholds. The utility does not calculate RWA, ECL, PD, LGD, EAD, capital, or large-exposure compliance.

## Migration and EWS aggregation

Compare only compatible snapshots. Separate new defaults, rating upgrades/downgrades, non-movers, new/closed exposures, and unknown prior/current ratings. Aggregate covenant and alert statuses by their original evidence and severity; do not convert alert counts into default probabilities without an approved model.

## Stress and simulation

Use approved engines and versioned assumptions for sensitivity, macro scenarios, survival, recovery, or Monte Carlo analysis. Record distributions, correlations, shocks, time horizon, random seeds where applicable, convergence/validation, and limitations. Scenario outputs are estimates, not observed losses or automatic provisions.

## Actions

Portfolio outputs may prioritize borrower-level review, data remediation, or authorized risk-appetite discussion. They cannot directly change ratings, limits, pricing, provisions, or enforcement. Route each action to the accountable single-obligor workflow and preserve human decision records.
