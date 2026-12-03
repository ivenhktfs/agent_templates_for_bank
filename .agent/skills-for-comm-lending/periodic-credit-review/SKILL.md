---
name: periodic-credit-review
description: "Conduct scheduled annual/interim corporate credit reviews, renewals, extensions, re-rating preparation, and event-driven reassessments against the last approved case. Use for annual review, facility renewal, credit-file refresh, new financial statements, ownership or management changes, covenant and collateral review, exception expiry, DID/VC refresh, rating migration, and amend/reduce/continue/exit recommendations. Do not roll forward approval, infer no change from missing data, or make autonomous renewal or ECL decisions."
---

# Periodic Credit Review and Renewal

Produce a current, delta-based review that revalidates material evidence and repayment capacity, records changes since approval, and routes a timely authorized continue, amend, renew, reduce, or exit decision.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [review-delta.md](references/review-delta.md) for the detailed domain checklist and decision rules.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Last approved immutable snapshot and review schedule
- Monitoring/EWS, covenant, collateral, account-conduct, actions, exceptions, and waiver history
- Current statements, research, ownership/KYB, representative, credential, and exposure evidence
- Bank review-frequency, materiality, rating, renewal, and delegated-authority policies

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and review-delta guide. Confirm review type, due/overdue status, scope, current template/policy/model versions, required authority, and last approved baseline.
2. Open a new case version linked to the prior approval. Copy forward only permitted fields and label their original verification date; never overwrite history.
3. Build a delta register for parties, group/control, management/representatives, business/industry, facilities, exposure, conduct, financials, rating inputs, collateral, guarantees, covenants, exceptions, legal/compliance, country/climate, and monitoring.
4. Commission targeted refreshes through OSINT, ownership DD, KYB, document intelligence, financial spreading, policy automation, valuations, Legal, Compliance, and other owners based on materiality and Bank requirements. Use relevant portfolio concentration/migration context from `portfolio-credit-review`. A full review is not replaced by web news or an EWS score alone.
5. Reconcile all current facilities, outstandings, contingent exposure, arrears, excesses, reviews, waivers, and conditions to systems of record as of a common cutoff.
6. Reperform required financial, repayment, exposure, rating, collateral, guarantee, covenant, and policy assessments using accepted current data. Show prior, current, change, and driver without hiding restatements or methodology changes.
7. Review monitoring effectiveness, recurring exceptions, late reporting, unresolved alerts, credential/status reliance, model/version changes, drift, explanation or override issues, and whether prior conditions were completed on time. Route model concerns to `credit-model-governance`.
8. Draft balanced findings and options: continue, renew, amend, reduce, increase, restructure, or exit as applicable. State conditions, pricing/structure inputs without decision authority, and new monitoring needs.
9. Run the appropriate independent review and approval gates. Do not treat expiry of the old approval as automatic renewal or absence of alerts as evidence of stable credit.
10. Freeze the human review decision, update the baseline and next review, hand changed terms to documentation/monitoring, and route workout or exit where authorized.

## Non-delegable controls

- Missing current evidence means overdue/incomplete, not “no change.”
- Do not compare periods or ratings without adjusting for restatement, model, mapping, group, and methodology changes.
- Do not infer ECL stage or capital treatment from the review narrative; hand required evidence to the appropriate Bank process.
- Overdue reviews and expired exceptions require visible escalation under Bank policy.

## Required outputs

- Prior-versus-current delta and evidence-freshness register
- Refreshed financial/repayment, rating, exposure, security, and policy assessments
- Prior-condition and monitoring effectiveness review
- Draft continue/renew/amend/reduce/restructure/exit options
- Authorized review decision and new approved baseline

## Handoff

Use upstream skills for targeted evidence, `credit-approval-pack` for a decision pack, `credit-documentation-disbursement` for amended terms, and `credit-workout-exit` for authorized problem-loan or exit handling. Return monitoring obligations after the new baseline is approved.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
