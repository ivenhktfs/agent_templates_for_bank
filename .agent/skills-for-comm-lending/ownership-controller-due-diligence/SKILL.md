---
name: ownership-controller-due-diligence
description: "Perform corporate-holder due diligence for bank lending: verify shareholders, beneficial owners, controllers, directors, legal representatives, authorized signatories, guarantors, nominee or trustee indicators, share pledges, group structure, economic dependency, and connected-party candidates. Use for UBO/holder checks, Mainland Chinese company legitimacy and representative verification, DID/VC enterprise credentials, ownership-tree reconciliation, and group exposure preparation. Do not declare UBO completeness, legal control, AML clearance, or enforceability without authorized review."
---

# Ownership, Holder and Controller Due Diligence

Build a claim-level, evidence-linked ownership and authority picture, reconcile it to CIF/KYB records, and expose unresolved holdings, control, representation, and group-linkage issues before credit reliance.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [holder-checklist.md](references/holder-checklist.md) for the detailed domain checklist and decision rules.
- Read [did-vc-verification.md](references/did-vc-verification.md) for the detailed domain checklist and decision rules.
- Start graph analysis from [the ownership-path template](assets/ownership-paths.template.json) and run `python3 scripts/ownership_graph.py input.json [output.json]` for path arithmetic, cycle detection, and missing-percentage flags. It does not determine UBO or control.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Case parties and CIF/KYB records
- Registry extracts, constitutional documents, shareholder registers, filings, organization charts, and authorization evidence
- OSINT research leads and prior approved graph
- Bank-approved DID/VC trust configuration for Mainland entities where applicable
- Bank definitions for beneficial ownership, control, connectedness, and grouping

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls, holder checklist, and DID/VC guide when credentials are used. Scope borrowers, guarantors, material related entities, direct and indirect holders, controllers, directors, legal representatives, and authorized signatories.
2. Resolve each legal entity and natural person using Bank-approved identifiers and CDD records. Keep same-name candidates separate; never reconstruct masked identities.
3. Create a source-to-claim matrix. Record each holder’s ownership percentage, instrument/class, direct or indirect path, effective dates, voting or other control rights, nominee/trust indications, and evidence limitations.
4. Trace ownership upward through each material chain and downward for relevant subsidiaries. Use the deterministic graph utility for simple path products, unquantified paths, and circular-holding detection. Reconcile totals, dormant/historical records, cross-holdings, and unexplained gaps. Do not sum potentially overlapping paths automatically or calculate indirect ownership without the full path, evidence, and formula.
5. Analyze control separately from equity: voting agreements, board appointment rights, vetoes, management roles, trusts, powers of attorney, economic dependency, and other Bank-defined indicators. Map overlapping directors and officers as network leads with role, tenure, and source evidence. Propose, rather than legally determine, connectedness and group membership.
6. Verify representative and signatory authority from constitutional documents, board/shareholder resolutions, registry evidence, mandates, and specimen/signature controls as applicable. Record scope, expiry, revocation, and conflicting authority.
7. For supported Mainland entities, request only case-needed DID/VC claims. Verify issuer trust, proof, schema, status, holder/subject/representative binding, audience, nonce, freshness, and replay resistance; corroborate with independent registry/CIF evidence.
8. Assign `Verified`, `Verified with limitations`, `Not verified`, or `Not applicable` to each credential-supported claim set. Invoke registry/document/notarized/manual fallback where evidence is absent, invalid, stale, conflicted, or outside schema scope.
9. Reconcile the proposed graph to KYC/KYB, exposure, connected-party, collateral/guarantee, and prior approved records. Route discrepancies to the named Credit/Compliance/Legal reviewer.
10. Complete the DD pack with proposed and confirmed graphs separated, unresolved gaps, reliance limits, monitoring triggers, and reviewer dispositions.

## Non-delegable controls

- A shareholder is not automatically a beneficial owner or controller; a legal representative is not automatically an owner. A jurisdiction-specific PSC or registry threshold is not a universal UBO test.
- Treat journalistic, aggregative, or lawfully accessible leaked-data references as investigative leads only; do not handle restricted content outside approved procedures.
- A cryptographically valid VC proves only the signed claims within issuer/schema scope and as-of time, not overall legitimacy, UBO completeness, KYC/AML completion, enforceability, or creditworthiness.
- Fail closed on untrusted, revoked, expired, replayed, mismatched, stale, or unknown material credential status.
- Do not store raw VC/VP or wallet content by default; retain only permitted minimized receipts and claim evidence.

## Required outputs

- Entity, holder, controller, representative, and signatory registers
- Versioned direct/indirect ownership and control graph
- Claim-to-evidence and discrepancy matrices
- DID/VC itemized verification receipts and fallback tasks where used
- Group/connected-party candidates, exposure-handoff scope, and unresolved DD issues

## Handoff

Provide accepted identity claims to `corporate-onboarding-kyb`, confirmed/proposed grouping to exposure and credit analysis, representative authority to origination/documentation, and credential status/expiry events to `loan-monitoring-ews` and `periodic-credit-review`.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
