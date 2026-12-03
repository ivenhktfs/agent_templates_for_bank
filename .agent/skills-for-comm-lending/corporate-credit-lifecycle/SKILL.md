---
name: corporate-credit-lifecycle
description: "Route and govern bank corporate-lending work from onboarding and origination through document intelligence, financial analysis, policy checks, approval, documentation, monitoring, portfolio and periodic review, model governance, workout, repayment, and exit. Use for ambiguous or cross-stage credit requests, new-money proposals, renewals, amendments, annual/event reviews, watchlist cases, model or policy support, case handoffs, and credit-file completeness checks. Select one accountable lifecycle skill while preserving evidence, decision rights, and gate status."
---

# Corporate Credit Lifecycle Router

Create or resume one controlled case packet, select the correct lifecycle workflow, and prevent work from crossing a credit gate without the required evidence and human authority.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [lifecycle-map.md](references/lifecycle-map.md) for the detailed domain checklist and decision rules.
- Read [hk-control-baseline.md](references/hk-control-baseline.md) for the detailed domain checklist and decision rules.
- Read [research-integration.md](references/research-integration.md) when applying research-paper recommendations; distinguish implemented controls from unapproved automation ideas.
- Start structured cases from [the case-packet template](assets/case-packet.template.json).
- Run `python3 scripts/validate_case_packet.py input.json [output.json]` before handoff or gate submission; its result is structural validation only, not compliance or credit approval.
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template; preserve its control and open-issue sections.

## Inputs

- User request and case purpose
- Existing case packet or prior approved snapshot
- Bank policy, role, template, and jurisdiction configuration
- Available evidence and system-of-record references

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Read the shared control contract and lifecycle map. Determine whether the request is new money, onboarding only, amendment, renewal, scheduled review, event review, monitoring, workout, repayment/exit, or a combination.
2. Create or locate the case using CIF, registration identifier, borrower, facility, and prior case IDs. Check duplicates, case version, template family, jurisdiction, owner, purpose, and authorization to initiate.
3. Classify the request by materiality and urgency using Bank rules. Do not invent thresholds. Identify whether independent review, Legal, Compliance, Privacy, Finance, Model Risk, or Credit Administration must participate.
4. Select the single accountable lead skill. Name supporting skills for parallel evidence work, but do not create duplicate cases or conflicting approvals.
5. Build the stage checklist and evidence cutoff. Load only approved prior data; label copied-forward fields and stale evidence.
6. Run the entry gate for the selected stage. Route missing or conflicting evidence back to the responsible skill instead of filling gaps by inference.
7. Coordinate outputs through the shared handoff contract. Preserve challenges, exceptions, approvals, and rejected alternatives.
8. At completion, validate the exit gate, freeze the relevant snapshot, activate monitoring obligations or closure actions, and log the next review or retention event.

## Non-delegable controls

- Never route a request directly to approval because a draft memo already exists.
- Do not allow the router to approve, decline, clear AML, determine enforceability, or release funds.
- If roles overlap in a small team, require documented compensating controls and independent review.
- When the request spans several stages, resume from the last valid approved snapshot rather than restarting or skipping gates.

## Required outputs

- Case routing decision and accountable skill
- Stage checklist and required roles
- Case packet with evidence and gate status
- Handoff or returned-for-evidence task list
- Next review, monitoring, or closure event

## Handoff

Use the route table in `references/lifecycle-map.md`. Emit the completed case-packet sections and a handoff to the selected lead skill; include blocked gates and unresolved ownership explicitly.

Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters in the handoff. Do not report the lifecycle stage as complete until its authorized gate is recorded.
