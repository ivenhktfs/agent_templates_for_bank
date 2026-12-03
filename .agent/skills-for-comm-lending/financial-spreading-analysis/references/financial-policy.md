# Financial spreading and analysis policy

## Source preservation

For every value retain document version, entity, statement, note, page/table/cell or bounding box, original caption, sign, value, unit, currency, period start/end, consolidation basis, audit status, framework, extraction version, and reviewer action.

## Accounting normalization

1. Preserve source values before transformation.
2. Normalize units and signs explicitly; never mix thousands and millions.
3. Map captions using statement context, notes, accounting policy, entity type, and Bank rules—not caption text alone.
4. Separate source-caption mapping from line-level analytical adjustments.
5. Link original and restated periods and identify which version prior analysis used.
6. Flag partial years, inconsistent periods, changed consolidation, acquisitions/disposals, missing notes, and policy differences.
7. Use dated FX with rate type, source, base/quote, and transformation; never interchange period-average and period-end rates silently.
8. Reconcile before ratios. Material unresolved imbalances block automated analysis unless an authorized reviewer records a limitation.
9. Provide Bank-approved analytical normalization, not a claim of full HKFRS/IFRS/PRC GAAP statutory conversion.

## Minimum analysis configuration

The Bank must approve formulas, inclusions, annualization, sign conventions, materiality, and treatment of leases, one-offs, minorities, perpetuals, related-party balances, and restricted assets. Typical measures include:

- operating earnings/EBITDA proxy and interest coverage;
- gross/net margins and significant revenue/cost/profit movements;
- current ratio, liquidity, restricted cash, and working-capital days;
- adjusted borrowed funds, tangible net worth, total equity, debt/EBITDA, debt/TNW, debt/equity, and liabilities/assets;
- operating cash flow, cash conversion, capital expenditure, investments, and related-party flows;
- cash flow available for debt service versus scheduled principal and interest (DSCR), balloon/maturity concentration, and sensitivity;
- group exposure, collateral coverage as separate facility analysis, and approved expected-loss presentation only in its labelled context.

## Forecasts and scenarios

Separate historical fact, management forecast, analyst estimate, and Bank-approved stress scenario. Record assumptions, horizon, formula/model version, and responsible reviewer. A scenario is not a forecast; a generated narrative is not a validated PD, ECL, or capital parameter.

## Calculator contract

`scripts/financial_calcs.py` accepts JSON containing a formula manifest and normalized numeric inputs. It supports only explicitly configured formulas and returns input/formula lineage, denominator flags, and `not_computable` instead of inventing results. Example configuration is illustrative and must be approved before production reliance.

Run:

```bash
python3 scripts/financial_calcs.py input.json output.json
```

Input shape:

```json
{
  "case_id": "CASE-ID",
  "formula_manifest": {"id": "BANK-FORMULAS", "version": "APPROVED-VERSION", "approved_by": "ROLE"},
  "inputs": {"revenue": 1000, "gross_profit": 300, "debt": 400, "ebitda": 120},
  "requested": ["gross_margin", "debt_to_ebitda"]
}
```

Supported IDs are `gross_margin`, `net_margin`, `current_ratio`, `debt_to_ebitda`, `debt_to_tnw`, `liabilities_to_assets`, `interest_coverage`, `debt_service_coverage_ratio`, and `debt_to_equity`. DSCR uses `cash_flow_available_for_debt_service / scheduled_debt_service`; debt/equity uses `debt / total_equity`. Their definitions are configurable only by changing the named input mapping in a reviewed release; the script does not infer missing captions, annualize values, or determine whether source items belong in a numerator or denominator. Zero or negative denominators return `not_computable` for qualitative review.
