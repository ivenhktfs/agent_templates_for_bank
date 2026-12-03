---
name: credit-model-governance
description: "Govern AI, statistical, and machine-learning models used across bank corporate lending, including rating support, anomaly detection, EWS, alert prioritization, viability, propensity-to-pay, recovery, extraction, and explainability. Use for model inventory, validation, SHAP or LIME reason-code review, challenger analysis, drift and override monitoring, model changes, limitations, and suspension decisions. Treat explanations as model diagnostics rather than causal, legal, or credit proof; only authorized Model Risk and business owners may approve or withdraw production reliance."
---

# Credit Model Governance

Control model provenance, validation, explainability, monitoring, and change across the lending lifecycle so that analytical outputs remain reviewable and appropriately limited.

## Required resources

- Read [the shared control contract](references/control-contract.md) before starting and apply it to every output.
- Read [model-validation-and-explainability.md](references/model-validation-and-explainability.md) for validation and explanation requirements.
- Start model records from [the model-record template](assets/model-record.template.json).
- Use [the output template](assets/output-template.md) unless the Bank supplies a mandatory template.

## Inputs

- Model purpose, owner, version, training/design lineage, approved use, and prohibited use
- Data coverage, representativeness, quality, rights, labels, and outcome definitions
- Independent validation, performance, stability, fairness where applicable, and limitation evidence
- Explanation method, reason-code mapping, monitoring thresholds, overrides, and change history

If a material input is missing, continue only with clearly labelled provisional work or return a targeted request. Never fabricate values, source coverage, approvals, or legal status.

## Workflow

1. Classify the tool as deterministic rules, statistical/ML model, generative AI, extraction model, or hybrid. Identify every lifecycle decision it informs and every prohibited use.
2. Register model/version ownership, implementation hash or immutable reference, training and validation datasets, features, outcome definitions, approval, effective dates, and dependencies.
3. Require independent validation proportionate to materiality: conceptual soundness, data quality, discriminatory power or accuracy where relevant, calibration, stability, sensitivity, limitations, and reproducibility.
4. For EWS and recovery models, evaluate logistic regression, gradient boosting, random forest, neural network, survival, propensity, or segmentation methods only as approved candidates; do not select a method from a research narrative alone.
5. Validate SHAP, LIME, feature attribution, generated explanations, and reason codes against the actual model/version. Test stability and comprehensibility; never describe association or attribution as causation.
6. Bind each production output to model version, input cutoff, data-quality status, applicable population, explanation/reason codes, confidence or uncertainty where supported, and reviewer action.
7. Monitor drift, missingness, outcome performance when labels mature, alert rates, overrides, exceptions, segment performance, and operational failures. Distinguish input-data incidents from model deterioration.
8. Route threshold breach, material change, misuse, or unexplained behavior to Model Risk and the business owner. Record continued-use conditions, rollback, suspension, and impacted-case review by authorized humans.

## Non-delegable controls

- No unvalidated ML score, propensity, explanation, or generated reason code may determine credit, rating, default, ECL, collections conduct, enforcement, or closure.
- Do not reuse a model outside its approved population, purpose, geography, data rights, or time horizon without review.
- Generative narratives must reproduce approved calculations and registered reason codes, not invent new rationales.
- Model explainability does not establish fairness, legality, regulatory compliance, or causality.

## Required outputs

- Model inventory and approved-use/prohibited-use record
- Independent validation and limitations summary
- Version-bound explanation and reason-code register
- Drift, performance, override, and incident monitoring pack
- Change, rollback, suspension, and affected-case review tasks

## Handoff

Provide approved model metadata and restrictions to the accountable lifecycle skill, and route validation or suspension matters to authorized Model Risk. Include `case_id`, `case_version`, evidence IDs, gate status, open issues, required role, and undecided matters.
