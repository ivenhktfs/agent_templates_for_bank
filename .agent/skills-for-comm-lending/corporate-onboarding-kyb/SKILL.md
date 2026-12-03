---
name: corporate-onboarding-kyb
description: "Coordinate corporate customer onboarding, KYB and customer due-diligence evidence for bank lending, including new-to-bank customers, existing-customer refreshes, borrowers, guarantors, material related entities, ownership records, representative authority, sanctions/AML system handoffs, risk-rating inputs, and periodic or trigger-based CDD refresh. Use when preparing KYB files, checking CDD completeness, reconciling registry and DID/VC evidence, or resolving onboarding exceptions. Do not autonomously clear sanctions/AML alerts, assign final customer risk, or decide suspicious-activity reporting."
---

# Corporate Onboarding and KYB Coordination

Assemble a complete, purpose-limited KYB/CDD evidence pack and route authoritative checks and exceptions to the Bank’s responsible functions without confusing research evidence with formal clearance.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [kyb-checklist.md](references/kyb-checklist.md) for the detailed domain checklist and decision rules.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Approved onboarding purpose and customer/case identifiers
- Ownership/controller DD pack and DID/VC verification receipts where used
- Bank CDD/KYB policy, customer risk methodology, and required-document matrix
- Authoritative KYC/AML/sanctions system references and internal account/customer history

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and KYB checklist. Confirm onboarding or refresh type, customer role, products/channels, jurisdictions, purpose, expected activity, and responsible RM and Compliance owners.
2. Reconcile legal identity, registration, address, business activity, licenses, ownership/control, representatives, and contact records to CIF and authoritative sources. Use existing verified evidence only if fresh and permitted for this purpose.
3. Obtain and validate required corporate documents, ownership records, identity evidence, authorizations, tax/residency declarations where applicable, and expected transaction/loan-purpose information under the Bank’s current policy. Use `credit-document-intelligence` for controlled extraction and source verification where documents are scanned or structurally complex.
4. Consume ownership/controller findings without recomputing or hiding unresolved chains. Ensure required natural-person CDD is performed through approved Bank channels with minimum necessary personal data.
5. Create tasks for sanctions, PEP, AML, fraud, and other screening in the Bank’s authorized systems. Record system-of-record case/reference, timestamp, scope, and status; never replace this with web searching or VC validation.
6. Document expected account/facility activity, source of funds/wealth where required, repayment source, countries, counterparties, and delivery channels. Identify inconsistencies with the business profile and research evidence.
7. Support the Bank’s customer risk assessment by supplying structured evidence and unresolved factors. Do not invent weights, scores, risk ratings, or automatic acceptance.
8. Route conflicts, expired documents, high-risk factors, unverifiable holders/representatives, and unavailable status checks to authorized reviewers. Keep restricted investigation data segregated and avoid tipping off.
9. Record the authorized onboarding disposition, conditions, refresh/verification dates, ongoing monitoring obligations, and next CDD review. If not approved, hand back the precise gaps rather than marking complete.

## Non-delegable controls

- OSINT and DID/VC results support evidence but never independently complete CDD, UBO, PEP, sanctions, or AML requirements.
- Only the authorized Bank function may resolve alerts or determine reporting obligations; do not disclose restricted alerts or suspicious-activity considerations to the customer or unauthorized users.
- Cross-border and credential data flows require Bank privacy/legal approval; user-mediated sharing is not automatic compliance.
- Do not onboard a different group entity under an existing CIF merely because names or addresses match.

## Required outputs

- KYB/CDD completeness and discrepancy register
- Authoritative screening/compliance task references with itemized statuses
- Customer-risk evidence pack and unresolved risk factors
- Authorized onboarding disposition or returned/blocked actions
- Refresh, monitoring, retention, and permitted-reuse record

## Handoff

After authorized onboarding acceptance, hand verified party and status references to `loan-origination-intake`; unresolved ownership returns to `ownership-controller-due-diligence`; material events go to `loan-monitoring-ews`; no credit approval is implied.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
