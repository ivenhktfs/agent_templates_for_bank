---
name: facility-security-structuring
description: "Assess and draft corporate-lending structures covering term loans, revolving and trade facilities, overdrafts, guarantees, collateral, security, repayment schedules, covenants, conditions precedent/subsequent, waivers, and monitoring obligations. Use for facility design, collateral and guarantee assessment, LTV/haircut and currency-mismatch analysis, repayment-profile alignment, cross-border security issues, risk/mitigant drafting, and amendment or renewal structuring. Do not autonomously determine enforceability, approve pricing, waive policy, or rely on collateral instead of repayment capacity."
---

# Facility, Security and Covenant Structuring

Translate verified borrower needs and repayment analysis into a coherent proposed structure with traceable mitigation, legal review issues, conditions, and measurable monitoring obligations.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [structuring-checklist.md](references/structuring-checklist.md) for the detailed domain checklist and decision rules.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Origination request and proposed customer terms
- Accepted financial/repayment analysis and group exposure
- Collateral, guarantee, title, valuation, insurance, and existing-security evidence
- Bank product, credit, collateral, guarantee, covenant, delegation, and exception policies
- Legal and cross-border issues register

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and structuring checklist. State the problem the structure solves: eligible purpose, amount, currency, timing, cash-conversion cycle, repayment source, tenor, and customer constraints.
2. Compare the requested structure with repayment capacity, existing debt, maturity concentration, working-capital needs, group exposure, and Bank appetite. Present alternatives and trade-offs without inventing approval authority.
3. Draft each facility separately: product, limit, availability, purpose, disbursement mechanics, currency, tenor, amortization/balloon, pricing inputs, fees, repayment, and proposed conditions.
4. Inventory existing and proposed collateral/guarantees. Verify provider, ownership/title, asset location, valuation/date/appraiser, priority, existing claims, eligibility, insurance, registration/perfection requirements, and realization dependencies.
5. Calculate only Bank-approved haircut, LTV, collateral-coverage, guarantee-support, and exposure measures. Record realization cost/time, currency mismatch, concentration, correlation, climate/location, and cross-border factors. Keep obligor rating and facility mitigation separate.
6. Identify guarantee scope, capacity, limitations, corporate benefit/authority issues, financial condition of guarantor, counter-indemnities, and enforceability questions for Legal; do not assume a group guarantee is effective support.
7. Design covenants and conditions from actual risks and Bank policy. Define metric formula, source, test frequency, threshold, cure period, evidence, owner, breach/waiver route, compliance-certificate recalculation, and reporting due dates. Avoid unmonitorable or duplicative terms and ensure the contractual definition can be reproduced from available data.
8. Build the risk/mitigant matrix without double counting. State residual risk, unsupported mitigants, conditions precedent/subsequent, information undertakings, EWS triggers, and required post-lending checks. Include base/downside repayment and collateral scenarios where approved, with assumptions separated from facts.
9. Run policy and completeness checks through `credit-policy-automation` where deterministic, obtain Credit/Legal/Compliance review of material issues, and produce a proposed—not approved—term sheet and monitoring specification.

## Non-delegable controls

- Never allow collateral coverage to mask inadequate primary repayment or unverified title/enforceability.
- Do not call a guarantee, covenant, or CP effective until authorized Legal/Credit review is recorded.
- Do not invent valuations, haircuts, thresholds, prices, waiver rights, or regulatory capital relief.
- Where a term cannot be monitored by available systems/data, flag the operational gap before recommendation.

## Required outputs

- Facility-by-facility proposed structure and alternatives
- Collateral/guarantee eligibility, coverage, enforceability, and legal-issue registers
- Risk/mitigant and residual-risk matrix
- Covenant, CP/CS, information, waiver, and monitoring obligation register
- Policy exceptions and Credit/Legal review tasks

## Handoff

Send the proposed structure and unresolved issues to `credit-approval-pack`; after approval, send exact approved terms to `credit-documentation-disbursement` and obligation definitions to `loan-monitoring-ews`.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
