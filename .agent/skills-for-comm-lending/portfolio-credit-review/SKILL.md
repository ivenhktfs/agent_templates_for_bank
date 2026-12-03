---
name: portfolio-credit-review
description: "Analyze bank corporate-credit portfolios across obligors, connected groups, sectors, geographies, ratings, collateral, covenants, EWS alerts, and review coverage. Use for portfolio health checks, concentration and migration analysis, watchlist aggregation, stress or scenario preparation, model-signal segmentation, risk-appetite monitoring, and coordinated account reviews. Keep this portfolio workflow separate from single-loan monitoring; use approved data and models, disclose unknown classifications, and do not autonomously change limits, ratings, provisions, or credit decisions."
---

# Portfolio Credit Review

Aggregate controlled obligor and facility evidence into reproducible portfolio views, concentration measures, scenario inputs, and owned review actions without hiding data-quality gaps.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [portfolio-review-controls.md](references/portfolio-review-controls.md) for aggregation, scenario, and action rules.
- Start from [the portfolio-exposure template](assets/portfolio-exposure.template.json).
- Run `python3 scripts/portfolio_metrics.py input.json [output.json]` for deterministic exposure and concentration arithmetic.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template.

## Inputs

- Authoritative exposure snapshot, obligor/group hierarchy, limits, ratings, and review status
- Common base currency, exposure measure, as-of date, FX evidence, and inclusion rules
- Sector/geography classifications, covenant/EWS outcomes, collateral and workout status
- Approved concentration, risk-appetite, stress, scenario, and model configurations

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Freeze the portfolio snapshot, exposure definition, base currency, as-of date, perimeter, and source systems. Reconcile totals to authoritative records before aggregation.
2. Resolve duplicate facilities and obligors. Apply the approved connected-group hierarchy and record ungrouped or conflicted entities rather than silently treating them as independent.
3. Aggregate exposure and limits by obligor, group, sector, geography, rating, collateral, and other approved dimensions. Preserve `unknown` categories and coverage ratios.
4. Calculate top-N shares and concentration measures using the deterministic utility. Interpret results only with the configured exposure measure and population.
5. Compare rating migration, new/closed EWS signals, covenant breaches, stale reviews, collateral deterioration, and workout transitions with the prior approved snapshot.
6. Prepare stress or Monte Carlo scenarios only in Bank-approved engines with versioned assumptions, correlations, distributions, shocks, and limitations. Do not generate scenario probabilities from narrative alone.
7. Segment outcomes for review prioritization using approved rules or governed models. Validate any model-based ranking through `credit-model-governance`; retain contrary evidence and human override reasons.
8. Assign portfolio actions to the accountable single-obligor skill. Portfolio review may recommend reviews or limit assessment but cannot change a rating, limit, provision, or approval itself.
9. Report coverage, stale data, excluded items, unknown classifications, model incidents, and reconciliation differences alongside every conclusion.

## Non-delegable controls

- Never hide unknown group, sector, rating, or currency data inside an assumed low-risk category.
- Do not sum exposures with different as-of dates, measures, or currencies without controlled normalization.
- Concentration arithmetic is not a regulatory-limit or large-exposure determination.
- Portfolio-level alerts do not replace borrower-level verification and authorized action.

## Required outputs

- Reconciled portfolio snapshot and coverage report
- Exposure, concentration, migration, EWS, covenant, and review tables
- Versioned scenario inputs/results and model-governance links where applicable
- Owned borrower-level review and data-remediation actions
- Limitations, unknowns, exclusions, and prior-snapshot changes

## Handoff

Route individual cases to `loan-monitoring-ews`, `periodic-credit-review`, or `credit-workout-exit`, and model concerns to `credit-model-governance`. Include portfolio snapshot ID, case IDs where applicable, evidence IDs, gate status, open issues, required role, and undecided matters.
