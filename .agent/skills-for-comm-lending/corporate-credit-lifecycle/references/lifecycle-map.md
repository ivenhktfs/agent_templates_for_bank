# Lifecycle map and routing table

## Route selection

| Request pattern | Accountable lead skill | Typical supporting skills | Required next gate |
|---|---|---|---|
| Understand a company, group, market, management, digital footprint, or adverse events from public sources | `osint-company-research` | Ownership DD when relationships are material | Research evidence accepted; no credit decision implied |
| Verify shareholders, beneficial owners, controllers, legal representatives, authorized signatories, ownership paths, or group links | `ownership-controller-due-diligence` | OSINT; KYB; DID/VC verification | Material identities and relationships resolved or exception/blocked |
| Onboard a corporate customer or refresh KYB/CDD | `corporate-onboarding-kyb` | Ownership DD; OSINT; Bank KYC/AML systems | Authorized Compliance/KYB disposition |
| Capture a new loan request, amendment, renewal request, or borrowing purpose | `loan-origination-intake` | OSINT; KYB; policy automation | Origination completeness and authority to proceed |
| Extract financial fields, tables, entities, or clauses from scans, PDFs, statements, contracts, or certificates | `credit-document-intelligence` | Financial analysis; monitoring; documentation | Material fields source-verified and extraction issues dispositioned |
| Spread statements, normalize accounting, calculate ratios/DSCR, assess repayment, detect changes, or prepare rating inputs | `financial-spreading-analysis` | Document intelligence; OSINT; ownership DD | Verified statements and deterministic analysis accepted |
| Translate approved policy into rule packs or evaluate eligibility/policy checks | `credit-policy-automation` | Accountable lifecycle skill; Compliance/Legal where interpretive | Effective-dated results and exceptions reviewed |
| Design facilities, repayment, collateral, guarantees, covenants, or conditions | `facility-security-structuring` | Financial analysis; policy automation; Legal; Credit Risk | Structure and mitigation assessment completed |
| Prepare or independently review a credit memorandum, exceptions, rating rationale, reason codes, or approval pack | `credit-approval-pack` | All upstream skills; model governance | Authorized approval, decline, escalation, or return |
| Govern rating/EWS/extraction/generative models, validation, SHAP/LIME, drift, overrides, or suspension | `credit-model-governance` | Model owner; Model Risk; accountable lifecycle skill | Authorized validation, conditional use, change, or suspension |
| Check legal documents, conditions precedent, security perfection, or drawdown readiness | `credit-documentation-disbursement` | Document intelligence; Credit Administration; Legal; Operations | Human disbursement authorization and monitoring activation |
| Track one obligor's limits, covenants, collateral, account conduct, adverse events, or early-warning signals | `loan-monitoring-ews` | Document intelligence; OSINT; financial analysis; model governance | Action closed, review opened, or workout escalated |
| Analyze portfolio concentration, rating migration, EWS aggregation, review coverage, or stress scenarios | `portfolio-credit-review` | Monitoring; periodic review; model governance | Portfolio actions routed to accountable borrower-level owners |
| Conduct annual/interim review, renewal, re-rating, or compare with the last approval | `periodic-credit-review` | OSINT; ownership DD; financial analysis; policy automation; portfolio review | Authorized review/renewal decision |
| Manage watchlist, restructuring, recovery scenarios/NPV, repayment, security release, or closure | `credit-workout-exit` | Financial analysis; OSINT; model governance; Legal; Credit Risk; Operations; Finance | Authorized workout decision or verified closure |

## State model

`Draft → EvidenceCollection → DocumentExtraction where applicable → IdentityVerification where applicable → Verification → AnalysisReady → CreditAssessment → IndependentReview → ExceptionApproval where needed → Approval → Documentation → DisbursementReadiness → Monitoring → PeriodicReview or EventReview or PortfolioReview or Workout → Closed`

Allow backward transitions for evidence, challenge, and rework. Do not treat `unknown`, timeout, unavailable status, or an unvalidated model output as success.

## Minimum gate set

- **G0 Initiation:** correct case, template, purpose, parties, owner, and authority.
- **G1 Evidence readiness:** required records obtained or approved exception; entity conflicts resolved; source rights checked.
- **G2 Verification:** material fields and identities verified; extraction and reconciliation issues dispositioned.
- **G3 Analysis readiness:** approved mappings, statements, calculations, exposures, policy packs, and model inputs.
- **G4 Independent review:** complete analysis, risks, mitigants, rating rationale, model limitations, and policy results.
- **G5 Approval:** exceptions and delegated authority satisfied; decision recorded by a human.
- **G6 Activation:** approved terms match documents; conditions and monitoring obligations established.
- **G7 Review/exit:** current review decision or verified repayment, release, closure, retention, and access actions.

## Parallel-work rule

Research, ownership DD, KYB, document extraction, policy preparation, and internal exposure reconciliation may run in parallel after G0. Analysis may use clearly labelled provisional inputs for planning, but material outputs and approval remain blocked until their verification gates pass.

Portfolio review and model governance run across cases and must reference, rather than overwrite, the accountable single-obligor case and human decision records.
