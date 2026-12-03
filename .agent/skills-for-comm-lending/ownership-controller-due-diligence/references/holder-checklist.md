# Holder and controller verification checklist

## Corporate existence and identity

- Legal name in original and English forms; former names; registration/USCC or approved identifier; jurisdiction; entity type; registered address; operating/registration status and effective time.
- Constitutional documents, business/company registration, listed-company filings where relevant, and approved CIF/KYB records.
- Exact entity match, source authority, status date, and discrepancies.

## Holders and ownership

- Direct holders, ownership percentages, share/unit classes, voting and economic rights, nominee/custodian/trust indications, effective dates.
- Complete indirect paths and calculations; cross-holdings, circular ownership, unresolved bearer/nominee or foreign-register gaps.
- Changes, transfers, capital contributions, pledges, freezes, charges, disputes, and other encumbrances relevant to credit.
- Beneficial-owner analysis using the Bank's applicable definition and evidence standard, not a generic percentage assumption.

## Control and group linkage

- Voting/control agreements, board appointment/removal rights, vetoes, management control, power of attorney, trust arrangements.
- Common directors/managers, guarantees, funding reliance, major customer/supplier dependency, shared assets/operations, and other economic-dependency evidence.
- Group head and linked-counterparty candidates; connected-party candidates for authorized determination.
- Existing and proposed exposure aggregation scope based on confirmed relationships only.

## Representatives and signatories

- Legal representative, directors, company secretary where relevant, authorized signatories, and authorized operators.
- Appointment, incumbency, resolutions, delegation, transaction-specific authority, limits, expiry/revocation, and signature verification reference.
- Authority to borrow, guarantee, grant security, sign documents, receive notices, and operate accounts must be assessed separately.

## Risk and dispute indicators

- Ownership disputes, litigation, regulatory actions, winding-up/dissolution or abnormal-operation indicators where relevant and verified.
- Material management/holder changes, unexplained complex structures, inconsistent registers, and opaque jurisdictions.
- Adverse information remains an allegation until its source and procedural status are established.

## Disposition

For every checklist item record `verified`, `verified_with_limitations`, `not_verified`, or `not_applicable`, evidence IDs, reviewer, and remaining action. Do not hide gaps behind an overall green status.

## Layered ownership-path analysis

Represent each ownership edge as holder → owned entity with percentage, instrument/class, effective dates, and evidence IDs. Keep voting rights, management control, nominee status, and other control edges separate from economic ownership.

The graph utility enumerates simple holder-to-target paths and multiplies percentages along each fully quantified path. For a path with percentages p1 ... pn, the path percentage is `p1 × ... × pn / 100^(n-1)`. It does not sum paths because cross-holdings, multiple instruments, circular holdings, and duplicate economic interests can double-count ownership.

Review all direct and indirect paths, unknown percentages, invalid edges, cycles, stale effective dates, share-class differences, nominee/custodian breaks, and foreign-registry gaps. Apply the Bank's applicable beneficial-ownership definition only after path and control review. Do not apply another jurisdiction's PSC concept or disclosure threshold as a universal UBO definition.

## Overlapping-director and officer networks

Record person/entity candidate ID, role, organization, appointment and cessation dates, source, and entity-match confidence. Use overlaps to discover potential group, control, dependency, or conflict leads. Common directors, professional nominees, company secretaries, or corporate-service providers do not by themselves prove beneficial ownership, control, collusion, or connected-party status.

## Investigative datasets

Use journalistic and lawfully accessible leaked-data indexes as source-attributed leads. Record their provenance, coverage, known limitations, legal restrictions, and independent corroboration. Do not place restricted investigation data in general research packs or infer guilt from appearance in a dataset.
