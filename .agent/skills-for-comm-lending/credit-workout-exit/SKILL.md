---
name: credit-workout-exit
description: "Coordinate corporate watchlist, problem-loan, restructuring, forbearance, recovery, repayment, refinancing exit, security release, and facility-closure workflows for a bank. Use for material deterioration, distressed borrowers, covenant/default assessment preparation, restructuring options, recovery tracking, settlement, full repayment, collateral or guarantee release, facility closure, and post-closure retention. Do not autonomously declare default, provide legal enforcement opinions, approve forbearance, file proceedings, move recovery funds, or release security."
---

# Credit Workout, Recovery and Exit

Preserve evidence and decision rights while assessing sustainable workout or orderly exit options, tracking authorized recovery actions, and verifying complete closure and release conditions.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [workout-exit-checklist.md](references/workout-exit-checklist.md) and [workout-scenarios.md](references/workout-scenarios.md) for the detailed domain checklist and decision rules.
- Start comparisons from [the workout-scenario template](assets/workout-scenarios.template.json) and run `python3 scripts/workout_scenarios.py input.json [output.json]` for explicit cash-flow NPV and Legal-reviewed sequential waterfalls.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- Current approved case, facility, exposure, collateral, guarantee, and legal records
- Monitoring/EWS evidence, latest financial/repayment analysis, and authorized watchlist/review decisions
- Bank workout, restructuring, default, recovery, provisioning/ECL handoff, release, and closure policies
- Legal, Compliance, Finance, Credit Risk, Operations, and borrower-provided evidence

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared controls and workout/exit checklist. Determine whether the request concerns watchlist assessment, operational restructuring support, recovery, planned exit, full repayment, or administrative closure.
2. Freeze the current exposure and evidence cutoff. Reconcile principal, interest, fees, contingent claims, arrears, collateral, guarantees, priorities, other creditors, and legal status to authoritative records.
3. Build a dated event and decision timeline. Separate alleged/default-trigger evidence, contractual breach confirmation, authorized default declaration, waiver/forbearance, and legal enforcement status.
4. Commission current financial and cash-flow analysis, business viability evidence, ownership/management changes, collateral/guarantee updates, and Legal/Compliance input. Segment distress and use survival, viability, or propensity-to-pay models only with `credit-model-governance`; avoid unsupported recovery, redefault, probability, or valuation assumptions.
5. Develop options such as cure, waiver, restructure, forbearance, refinance/exit, additional support, asset sale, recovery, or closure only within Bank policy. Compare cash-flow sustainability, exposure, timing, risks, conditions, required authority, and explicit recovery cash flows. Use the scenario utility for NPV arithmetic and amend-versus-enforce comparisons, but do not label the highest-NPV option optimal or automatically select it.
6. For restructuring, map old-to-new terms, borrower/group impact, security continuity/perfection, intercreditor issues, covenant/CP changes, rating/model inputs, and required approval. Never extend or waive informally.
7. For recovery, track only authorized actions, receipts, costs, allocations, settlement conditions, and system-of-record balances. Any recovery waterfall or legal priority requires Bank-approved rules and Legal/Finance validation; the utility applies only the supplied Legal-reviewed sequence. Collateral recovery and fire-sale estimates require current, dated valuation evidence and costs. OSINT may provide lawful asset leads, not proof of ownership or attachability.
8. For planned exit or repayment, verify all facilities and contingent exposures are included, outstanding obligations are cleared or validly transferred, fees/costs are settled, and required approvals exist before release.
9. Prepare security/guarantee release and closure checklists with authorized approvals, discharge/registration actions, original-document handling, limit closure, and system reconciliation. Do not release based solely on a customer statement.
10. Archive the final decision, recovery/closure evidence, residual obligations, retention/legal hold, restricted-data handling, access changes, and lessons for policy/monitoring without inferring historical facts.

## Non-delegable controls

- No autonomous default, enforcement, settlement, forbearance, restructure, provisioning/ECL, write-off, release, or closure decision.
- Do not communicate legal threats, waive rights, agree terms, or send personalized collections communications externally without authorized Bank channels and conduct/privacy review.
- Propensity, contact-time, channel, or recovery rankings require approved models and human review; no deceptive contact, credential use, or automated enforcement action.
- Do not use a valid credential or positive news as evidence that distress is resolved.
- A zero loan balance alone does not prove all contingent obligations, discharges, releases, and records are complete.

## Required outputs

- Current exposure/legal-status and event timeline
- Evidence-based workout/exit option comparison and approval pack inputs
- Authorized restructuring, recovery, or exit action register
- Repayment, release, discharge, and closure reconciliation
- Final archived record, retention/access actions, and monitoring lessons

## Handoff

Route restructures requiring new terms through `credit-approval-pack` and `credit-documentation-disbursement`; maintain active cases in `loan-monitoring-ews`; use `periodic-credit-review` for ongoing reassessment. Close only after authorized verification of all exit conditions.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
