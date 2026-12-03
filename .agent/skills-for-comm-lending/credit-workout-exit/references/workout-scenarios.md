# Workout scenario utility contract

## NPV comparison

Provide explicit scenario cash flows and an approved annual discount rate. The utility calculates:

`NPV = -upfront_costs + sum(cash_flow_amount / (1 + annual_discount_rate)^(period / periods_per_year))`

Periods are unique non-negative integers. `periods_per_year` defines the time unit. Cash flows may be negative when they represent supported costs or shortfalls; all amounts require assumptions and evidence at scenario level, with flow-level evidence where available.

If `baseline_scenario_id` is supplied, the utility reports each scenario's NPV delta to that baseline. It does not rank, recommend, or select an optimal option. NPV excludes any value not represented in the supplied cash flows and does not capture legal feasibility, conduct, reputation, ECL, capital, or approval by itself.

## Sequential recovery waterfall

The optional waterfall applies available proceeds to claims in the supplied unique `priority_order`. Each claim requires amount, priority basis, and evidence. `legal_review_reference` is mandatory.

The utility does not infer priority, same-ranking treatment, pro-rata allocation, interest accrual, security validity, or insolvency law. Same-priority/pro-rata claims require separate Legal-approved logic rather than an artificial sequence. Allocation arithmetic does not establish legal entitlement.

## Required review

Credit, Legal, Finance, Operations, and Compliance review their respective assumptions and decisions. Record sensitivity cases, taxes/costs, timing, collateral valuation, redefault or recovery probabilities only if approved and evidenced, and residual risks outside the arithmetic.
