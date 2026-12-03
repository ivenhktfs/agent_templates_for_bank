# Credit approval and review gates

## Pack completeness

- Correct case/template/version, decision requested, evidence cutoff, preparer, independent reviewer, and delegated authority.
- Complete borrower/guarantor/group, purpose, exposure, facility, financial, repayment, business/industry, risk, security, covenant, compliance, and monitoring sections.
- Every material value and factual assertion linked to accepted evidence or derived calculation lineage.
- Missing, conflicted, stale, and customer-supplied unverified information clearly displayed.

## Rating and model control

- Approved model/version, complete valid input snapshot, raw output, timestamp, and reproducibility record.
- Rationale addresses material strengths, weaknesses, and contrary evidence.
- Override records original/final grade, direction/magnitude, reason, evidence, authority, approval, expiry/review, and downstream impact without replacing the raw output.
- No LLM-generated PD, LGD, EAD, ECL stage, RWA, or regulatory approach presented as approved output.

## Policy and exception control

Each result is `pass`, `warning`, `fail`, `unknown`, or `not_applicable` with rule/version. Each exception records policy clause, breach/gap, rationale, compensating controls, owner, approver, approval time, expiry, and conditions. Silence or missing data is not an exception approval.

## Independent challenge

Test at minimum:

1. Correct entity, group, connected-party, and exposure scope.
2. Source quality, freshness, contradictions, and accounting comparability.
3. Primary repayment under base and approved downside scenarios.
4. Facility structure, security/guarantee enforceability status, and mitigation double counting.
5. Rating rationale, override, policy exceptions, country/climate, and operational feasibility.
6. Balanced alternatives, residual risk, and monitorable approval conditions.

## Decision record

Record `approved`, `approved_with_conditions`, `declined`, `returned`, `escalated`, or `withdrawn` only from the authorized system/user. Include decision maker/committee, authority, timestamp, exact approved terms, conditions, exceptions, dissent, validity/expiry, and next review. Lock the snapshot; corrections create a new version with reason and reapproval as required.
