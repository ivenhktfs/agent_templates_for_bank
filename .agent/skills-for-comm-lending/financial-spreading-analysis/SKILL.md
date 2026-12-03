---
name: financial-spreading-analysis
description: "Extract, spread, normalize, reconcile, and analyze corporate financial statements for bank credit assessment. Use for audited or management accounts, scanned Chinese or English statements, HKFRS/IFRS/IAS-based and PRC GAAP source frameworks, multi-period trends, ratios including DSCR and debt/equity, working capital, cash flow, debt service, anomaly review, forecasts, scenarios, and rating-model inputs. Preserve source values and use only Bank-approved mappings, formulas, anomaly models, and rating models; do not autonomously assign PD, ECL stage, capital treatment, or approval."
---

# Financial Spreading and Credit Analysis

Produce reproducible source-to-analysis financial statements, deterministic calculations, repayment analysis, and grounded credit observations with explicit accounting and evidence limitations.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [financial-policy.md](references/financial-policy.md) and [anomaly-and-trend-controls.md](references/anomaly-and-trend-controls.md) for the detailed domain checklist and decision rules.
- Use `credit-document-intelligence` for controlled OCR/table/VLM extraction and source-verification handoffs where needed.
- Use `python3 scripts/financial_calcs.py input.json output.json` for the supported ratios only after verifying the Bank-approved formula manifest and normalized inputs; the script records but cannot verify approval.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Origination-ready case and required financial periods
- Original statements, notes, schedules, management accounts, forecasts, and supporting documents
- Bank-approved chart of accounts, mappings, adjustments, formula dictionary, FX hierarchy, and materiality rules
- Debt/facility/exposure records and approved rating-model input specification

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and financial-analysis policy. Register each document version, entity, period, framework, consolidation basis, audit status, currency, unit, and source locator before extraction.
2. Classify digital text, scans, tables, notes, and language. Extract original caption, sign, value, unit, period, and note reference. Flag poor OCR, handwriting, missing pages, and unsupported layouts.
3. Verify all material values against the displayed source. Preserve original and restated periods separately; link corrections and reviewer actions.
4. Reconcile balance-sheet equations, cash-flow links, cross-foot totals, statement/note consistency, period lengths, units, currencies, consolidation, and audit qualifications. Block material analysis on unresolved imbalance unless an authorized limitation is documented.
5. Map source captions using Bank-approved contextual rules. Separate mapping from analytical adjustment; do not claim full statutory conversion between accounting frameworks.
6. Normalize units, signs, and dated FX explicitly. Record mapping/adjustment versions and obtain Finance/Credit sign-off for material or novel treatments.
7. Run reconciliation and quality checks before calculations. Use the bundled deterministic calculator only with an approved formula configuration; otherwise calculate through the Bank’s controlled tools.
8. Analyze trends and significant changes in performance, margins, liquidity, leverage, DSCR, debt/equity, working capital, cash conversion, debt, related parties, investments, loan receivables, off-balance-sheet items, and maturity concentration. Reconcile borrower ERP/GL or transaction data to statements where used. Apply deterministic anomaly rules or governed ML models with model/version and data-quality lineage; investigate anomalies rather than treating them as proof of fraud or distress.
9. Assess primary repayment capacity against scheduled principal and interest, borrower/group debt, seasonality, non-recurring items, restricted cash, and available evidence. Distinguish base facts, customer forecasts, analyst assumptions, and Bank-approved scenarios.
10. Prepare validated rating inputs without generating an unapproved score. Draft cited observations with contrary evidence and limitations, then obtain analyst review before approval-pack use.

## Non-delegable controls

- Never mix currencies, units, consolidation bases, restated/unrestated values, or period lengths silently.
- Zero or negative EBITDA/TNW and missing denominators require qualitative flags, not misleading numeric ratios.
- Collateral does not repair weak primary repayment or automatically improve obligor PD.
- Do not infer ECL stage from adverse news, an anomaly score, or a new rating; hand evidence to the Bank’s Finance/ECL process.
- DSCR and leverage results are not comparable unless debt, equity, cash-flow-available-for-debt-service, scheduled-debt-service, period, and adjustment definitions are consistent and approved.

## Required outputs

- Source-preserved and canonical statement sets
- Mapping, adjustment, FX, restatement, and reconciliation registers
- Versioned ratio, trend, exposure, debt-service, and scenario calculation pack
- Repayment-capacity and significant-change analysis
- Validated rating inputs, open issues, and Finance/Credit review tasks

## Handoff

Hand accepted calculations and rating inputs to `credit-approval-pack`, structure constraints to `facility-security-structuring`, new deterioration to `loan-monitoring-ews`, review deltas to `periodic-credit-review`, approved model concerns to `credit-model-governance`, and portfolio-compatible snapshots to `portfolio-credit-review`.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
