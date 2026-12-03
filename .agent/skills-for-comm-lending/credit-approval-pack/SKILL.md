---
name: credit-approval-pack
description: "Assemble and quality-check corporate credit memoranda, Moody-style or Bank-specific assessment templates, independent review packs, rating rationale, policy exceptions, exposure summaries, approval conditions, and committee materials. Use for new-money, renewal, amendment, annual-review, and event-review recommendations; independent credit challenge; override documentation; delegated-authority checks; and approval snapshot preparation. Do not autonomously approve or decline, invent ratings or policy results, conceal dissent, or present a generated recommendation as an authorized decision."
---

# Credit Memorandum and Approval Pack

Create a complete, balanced, evidence-linked approval pack that lets an independent reviewer challenge the proposal and an authorized human make a reproducible decision.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [approval-gates.md](references/approval-gates.md) and [explainability-and-rag.md](references/explainability-and-rag.md) for the detailed domain checklist and decision rules.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Verified origination, OSINT, ownership/KYB, financial, rating, facility, collateral, and policy outputs
- Bank template/version, rating model and override policy, delegated authorities, and required checklists
- Open issues, contrary evidence, exceptions, reviewer challenges, and proposed conditions

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and approval-gate guide. Confirm case type, template, decision requested, delegated authority, required approvers/committees, and independent reviewer.
2. Freeze the evidence cutoff and upstream versions. Check that all material inputs have passed their gates or carry explicit authorized exceptions; block unsupported material assertions.
3. Populate the Bank template from canonical data, retaining field-level source locators. Mark unresolved fields rather than filling them with plausible text.
4. Present the transaction, existing/proposed group exposure, purpose, structure, repayment, financial performance, business/industry, ownership/management, guarantor/security, covenants, country/climate, and other required sections.
5. Import or execute only the Bank-approved rating output with model/version and input snapshot. Link validation status, approved use, explanation method, and reason-code version through `credit-model-governance`. Draft rationale linking strengths, weaknesses, and contrary evidence. Keep model output, feature attribution, analyst rationale, human decision reasons, and any override separate.
6. Run policy, limit, connected-party, grouping, delegated-authority, documentation, completeness, and exception checks with effective-dated rule versions through `credit-policy-automation` where suitable. Route rather than hide failures or unknowns.
7. Draft balanced key risks and mitigants, residual risk, monitoring, CP/CS, and recommendation options. Use RAG/NLG only over an authorized, access-controlled corpus with source citations and reuse checks. State the primary repayment source before collateral support and identify what would change the recommendation.
8. Perform a red-team review: entity mismatch, stale evidence, one-sided narrative, calculation/period inconsistency, double-counted mitigation, unapproved model use, unresolved conflicts, and missing dissent.
9. Record independent challenge and preparer responses chronologically. Submit for authorized approval, escalation, return, or decline; never write an approval on the approver’s behalf.
10. After the human decision, freeze the approved snapshot, authority, conditions, exceptions, override, and commentary. Hand exact approved terms to documentation and monitoring.

## Non-delegable controls

- No unsupported “strong,” “acceptable,” “low risk,” or similar conclusion without evidence and Bank context.
- Do not equate internal rating, ECL, and capital/RWA; label each purpose and owner.
- Do not overwrite model outputs with overrides or omit original values and reasons. SHAP/LIME or generated explanations are not causal findings or the approver’s actual reasons.
- An approval recommendation is not an approval; only authorized humans may select and sign the decision.

## Required outputs

- Complete Bank-template credit memorandum and source map
- Rating result/rationale and separate override record where applicable
- Policy, exposure, authority, and exception results
- Independent challenge/response and unresolved-issue log
- Human decision record and immutable approved snapshot

## Handoff

Route approval to the Bank’s authorized workflow. If approved, hand to `credit-documentation-disbursement`; if returned, route to the responsible upstream skill; if declined/closed, follow `credit-workout-exit` only for applicable closure steps without treating decline as workout.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
