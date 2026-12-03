# Loan origination intake checklist

## Request and authority

- Request ID, channel, date/time, customer contact, RM, case owner, requested decision timing, and correspondence record.
- Exact requested facility terms and any customer conditions; do not overwrite the original request with analyst-normalized terms.
- Requester capacity and evidence of authority to apply, borrow, guarantee, grant security, or amend existing terms.

## Facility and purpose

- Product, amount, currency, availability, tenor, amortization/balloon schedule, repayment dates, interest/fees requested, and refinancing target.
- Detailed purpose/use of proceeds, counterparties/destination where known, supporting contracts/invoices, and prohibited/restricted-use questions under Bank policy.
- Primary and secondary repayment sources, expected timing, customer assumptions, and evidence required.
- Security, guarantees, covenants, conditions, and monitoring requested or offered.

## Existing relationship and exposure

- CIF/group/party IDs, all relevant existing limits and outstandings, on/off-balance-sheet and contingent items, currency, as-of time, and system source.
- Arrears, excesses, past restructures, waivers, exceptions, reviews, rating history, outstanding conditions, collateral/guarantees, and other banking facilities.
- Proposed changes shown separately from current approved values.

## Evidence plan

- Required financial periods, audit status, notes, management accounts, bank statements, forecasts, debt schedules, aged receivables/payables, investments, and loan receivables where relevant.
- Current registry/ownership/representative evidence, DID/VC or fallback path where applicable, KYB/CDD status, constitutional/authority documents.
- Industry/market research, property/asset valuations, insurance, title/security, cross-border, country/climate, and legal evidence as applicable.

## Origination gate

Record mandatory-item applicability, received version, verification owner, missing-item impact, requested due date, and any permitted exception. Route the case as `analysis_ready`, `return_for_evidence`, `blocked`, or `not_applicable` under Bank policy; do not equate analysis-ready with creditworthy.
