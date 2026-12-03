---
name: loan-origination-intake
description: "Capture and validate corporate loan applications and credit-case initiation for new money, renewals, amendments, increases, extensions, and event-driven requests. Use for loan-purpose and borrowing-request capture, applicant authority, document request lists, existing exposure and facility reconciliation, credit-template selection, completeness triage, and origination handoff. Do not make credit approval, pricing, legal, or customer-eligibility decisions."
---

# Corporate Loan Origination Intake

Turn a customer request into a complete, correctly versioned origination case with explicit purpose, repayment expectation, authority, exposure scope, evidence requirements, and unresolved issues.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [intake-checklist.md](references/intake-checklist.md) for the detailed domain checklist and decision rules.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Customer request and proposed terms
- Approved onboarding/KYB and party records
- Existing facilities, exposure, collateral, covenant, and prior credit records
- Bank product/policy rules, delegated initiation authority, and template matrix

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and intake checklist. Select new money, renewal, amendment, extension, increase, refinance, or event-driven case type and the effective Bank template.
2. Record the request verbatim before normalization: borrower, requested amount/currency, product, purpose, tenor, repayment profile, timing, pricing asked by customer, security/guarantee offered, and special conditions.
3. Verify who made the request and their authority to initiate, borrow, guarantee, or grant security. Separate applicant representation from verified legal authority and route gaps to holder DD or documentation review.
4. Reconcile CIF, group, existing/proposed facilities, outstanding, commitments, contingent exposures, arrears, waivers, other banking facilities, and prior declines/conditions as of a stated timestamp.
5. Assess origination completeness against the Bank’s product, jurisdiction, listing status, Mainland/private-company, and template requirements. Produce a customer-friendly request list without exposing internal risk rules or restricted alerts.
6. Capture primary and secondary repayment-source expectations, use-of-proceeds evidence, proposed disbursement destination, and required post-lending fund-flow checks. Label customer statements until verified.
7. Run initial policy and eligibility checks through `credit-policy-automation` using effective-dated Bank rules. Record pass/warning/fail/review/unknown/not-applicable and route exceptions; never silently waive a missing requirement.
8. Identify parallel work orders for OSINT, ownership DD, KYB refresh, document intelligence, financial spreading, valuation, Legal, Compliance, country/climate, and rating inputs with owners and due dates.
9. Hold an origination readiness review. Output either a complete analysis-ready request, a returned request listing gaps, or a blocked/escalated case under Bank policy.

## Non-delegable controls

- Do not treat requested terms as approved terms or customer-provided repayment assertions as verified cash flow.
- Aggregate exposure only over the current confirmed entity/group scope; show proposed relationships separately.
- Do not invent missing product fields, borrowing resolutions, financial periods, or policy thresholds.
- Preserve prior approved versions and copy forward only fields permitted for the new case.

## Required outputs

- Versioned origination request and customer-term record
- Applicant authority and discrepancy tasks
- Existing/proposed exposure snapshot and group scope
- Required-evidence/request matrix and work orders
- Origination readiness disposition and analysis handoff

## Handoff

Send complete evidence and proposed terms to `financial-spreading-analysis` and `facility-security-structuring`; route incomplete identity/authority to the relevant DD/KYB skill; do not open an approval pack until upstream gates are satisfied or specifically authorized for parallel drafting.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
