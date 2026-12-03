# Model validation and explainability

## Scope and inventory

Cover deterministic scores with model-like use, statistical/ML rating or EWS models, anomaly detectors, segmentation, survival and propensity models, recovery forecasts, OCR/IDP/VLM extraction, generative AI, and third-party models. Record purpose, owner, version, dependencies, approved population, prohibited uses, and affected lifecycle gates.

A research paper's list of algorithms is not evidence of suitability. Select and compare methods using Bank-approved data, outcomes, validation design, operational constraints, and explainability needs.

## Validation

Assess conceptual soundness, target/outcome definition, data rights and quality, sample representativeness, temporal separation, leakage, class imbalance, missingness, feature construction, performance, calibration, stability, sensitivity, and reproducibility as applicable. Use holdout/out-of-time tests and challenger comparisons where relevant. Document limited default outcomes and survival censoring explicitly for EWS/workout models.

For extraction models, measure field/table/clause accuracy by document type and language, including abstention and material-error rates. For generative AI, test groundedness, citation fidelity, numerical reproduction, prohibited-content handling, and prompt-injection resistance. These evaluations do not replace source verification.

Validation must be independent and proportionate to materiality. Record limitations, conditions, approval, expiry/review date, and residual risk.

## Explainability and reason codes

SHAP, LIME, feature importance, counterfactuals, and generated narratives explain aspects of model behavior; they do not prove causal drivers or legally sufficient reasons. Bind explanations to the exact model and input version. Test local explanations for stability, fidelity, missing-data sensitivity, and consistency with approved reason-code wording.

Keep these layers separate:

1. Source facts and verified calculations.
2. Model output and uncertainty/data-quality status.
3. Model explanation or feature attribution.
4. Analyst assessment and contrary evidence.
5. Authorized human decision and actual reasons.

Do not convert a generic feature attribution into a borrower-specific adverse action, default rationale, or regulatory conclusion without authorized review.

## Monitoring and change

Monitor input missingness and drift, output distributions, alert and override rates, performance when outcomes mature, calibration, segment behavior, extraction errors, service failures, and user reliance. Define thresholds and owners before deployment. Distinguish data incidents, policy changes, population changes, and model deterioration.

Version every material change. Define rollback/suspension authority and identify affected live cases. Human overrides must include actual reasons and be monitored for training bias, circumvention, and inconsistent use; overrides are not automatically errors or automatically correct.
