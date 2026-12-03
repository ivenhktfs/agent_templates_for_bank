# Explainability, reason codes, and grounded drafting

## Required separation

Keep five layers visibly separate in the memorandum:

1. Verified source facts and deterministic calculations.
2. Raw rating/EWS/model output with version, input cutoff, and approved-use status.
3. SHAP, LIME, feature attribution, anomaly, or other model explanation.
4. Analyst rationale, contrary evidence, and proposed recommendation.
5. Authorized human decision, actual decision reasons, conditions, and override.

Do not present a model explanation as a causal driver or as the approver's reason. Record generic and case-specific reason-code versions and route material reliance through `credit-model-governance`.

## RAG and NLG controls

Use only approved, access-controlled corpora and case data with explicit reuse permission. Check entitlement at retrieval time, not only when the repository was built. Segregate restricted investigations, personal data, and legally privileged material according to Bank rules.

Every generated factual sentence must trace to evidence or an approved calculation. Generated recommendations and summaries are `ai_draft`. Preserve source citations, prompt/template version where required, model version, reviewer, corrections, and rejected alternatives. Do not create ratings, thresholds, policy exceptions, legal conclusions, or arithmetic in the narrative layer.

## Independent challenge

Test whether the explanation matches the production model/version, whether important contrary evidence is omitted, whether a reason code overstates causality, whether prior-deal retrieval is relevant and permitted, and whether generated wording changes the meaning of approved numerical or legal content.
