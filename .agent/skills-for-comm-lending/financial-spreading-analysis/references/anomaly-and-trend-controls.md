# Anomaly and trend controls

## Deterministic review

Compare only compatible entity, period, currency, consolidation, accounting, mapping, and restatement bases. Configure materiality and thresholds from Bank policy. Useful deterministic checks include cross-foot failures, unusual sign reversals, margin or leverage movement, liquidity decline, DSCR deterioration, large related-party flows, debt jumps, and mismatched certificate calculations.

Every flag must link to current/prior evidence, calculation version, threshold, and reviewer. An anomaly is a review prompt, not evidence of fraud, default, distress, or accounting misstatement.

## Model-based anomaly detection

Use statistical or ML anomaly detectors only after `credit-model-governance` validates the model, population, training data, outcome/proxy definition, drift monitoring, explanation, and operational thresholds. Record model/version, input snapshot, score, data-quality status, and explanation. Do not infer causality from feature attribution or anomaly scores.

## ERP/GL and bank-transaction inputs

Treat borrower ERP/GL and account data as additional sources requiring authorization, period/currency mapping, completeness checks, and reconciliation to statements and systems of record. Distinguish cash transactions, accounting entries, and off-bank obligations. Missing feeds and unreconciled differences remain visible.

## Compliance-certificate reconciliation

Preserve the borrower-submitted numerator, denominator, ratio, definitions, and certification. Independently recalculate from accepted normalized inputs and the executed-agreement definition. Record differences and obtain Credit/Legal review; do not silently substitute a Bank-standard ratio for the contractual definition.
