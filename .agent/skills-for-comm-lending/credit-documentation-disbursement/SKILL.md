---
name: credit-documentation-disbursement
description: "Coordinate post-approval corporate credit documentation, conditions precedent, legal review, security perfection, signatory authority, evidence completeness, drawdown checks, and monitoring activation. Use for facility agreements, guarantees, charges/mortgages, registrations, insurance, valuations, CP checklists, approved-versus-documented term reconciliation, disbursement-readiness packs, and deferral/waiver routing. Do not provide autonomous legal opinions, waive conditions, move funds, or mark security perfected without authoritative evidence."
---

# Credit Documentation and Disbursement Readiness

Ensure that executed documents and drawdown evidence match the authorized approval, required conditions are independently dispositioned, and every ongoing obligation enters monitoring before activation.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [documentation-checklist.md](references/documentation-checklist.md) for the detailed domain checklist and decision rules.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Immutable approved credit snapshot and exact terms
- Draft/executed facility, guarantee, security, and ancillary documents
- Legal, title, valuation, insurance, registration, authority, and CP evidence
- Bank disbursement, records, collateral, covenant, and loan-administration procedures

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and documentation checklist. Verify the approved snapshot, validity/expiry, conditions, exceptions, delegated authority, and any subsequent amendments.
2. Create a term-by-term approved-versus-documented comparison covering borrower, amount, currency, purpose, availability, tenor, repayment, pricing inputs, security, guarantees, covenants, CP/CS, default, waiver, and review terms. Use `credit-document-intelligence` for clause/table extraction only with exact locators and Legal/source verification.
3. Route discrepancies to Credit and Legal. Do not silently edit approved terms or accept document language that changes risk without the required reapproval.
4. Verify signing parties, incumbency, board/shareholder or other approvals, authorized signatories, witnessing/notarization/legalization where applicable, and transaction-specific authority using approved evidence.
5. Track Legal review of governing law, enforceability, guarantee/security scope, priority, cross-border registration, perfection, consent, and other legal issues. Record only the authorized Legal disposition, not an AI opinion.
6. Build the CP/CS checklist with exact evidence, owner, due date, reviewer, status, and waiver/deferral authority. Unknown, unavailable, or pending is not satisfied.
7. Verify collateral/guarantee setup, valuation validity, insurance, title, custody, registration/perfection evidence, and existing claims through authoritative records and responsible functions.
8. Prepare drawdown-readiness and final compliance checks for approved purpose, destination/account controls, required invoices/contracts, available limit, expiry, fees, required policy results, sanctions/AML system status where required, and outstanding CPs. Reconcile loan-system onboarding fields to the approved/executed records. Do not initiate funds movement.
9. Obtain the authorized disbursement decision and record the actual disbursement reference from the system of record. Reconcile partial or failed writes and duplicate callbacks.
10. Activate limits, documents, collateral, covenants, review dates, reporting, EWS, insurance/valuation expiry, and other obligations in monitoring. Archive the executed and approved versions with retention controls.

## Non-delegable controls

- No autonomous legal conclusion, CP waiver, drawdown approval, payment instruction, or security release.
- Do not expose sensitive execution documents or credentials to unapproved tools or general logs.
- Any material document-versus-approval mismatch returns to authorized Credit/Legal review.
- A timeout from a downstream system means unknown status until reconciled, not successful disbursement.

## Required outputs

- Approved-versus-executed term reconciliation
- Signatory/authority and Legal issue register
- CP/CS, perfection, insurance, valuation, and evidence checklist
- Human drawdown-readiness disposition and system-of-record reference
- Activated monitoring obligations and complete archived credit file

## Handoff

After authorized activation, hand the obligation register to `loan-monitoring-ews` and the approved baseline to `periodic-credit-review`. Return unresolved approval changes to `credit-approval-pack` and legal/document gaps to the named Bank owner.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
