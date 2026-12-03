# DID/VC enterprise verification profile

Use only after the Bank has approved the issuer, DID method/resolver, trust registry, schema, proof suite, status service, presentation channel, data flow, and legal/privacy treatment. Vendor statements alone are not authority.

## Case-bound presentation

1. Define the credit purpose and minimum claims needed.
2. Create a unique request with case/verifier audience, nonce/challenge, expiry, approved schemas, and permitted channel.
3. Obtain holder-authorized presentation. Obtain separate legal-representative or transaction authority evidence where required.
4. Do not place sensitive plaintext in QR/deep-link URLs, logs, analytics, or ledger payloads.

## Itemized verification

| Check | Required evidence |
|---|---|
| Issuer trust | Issuer DID resolved under the approved trust framework; issuer authorized for the schema and claim type |
| Cryptographic proof | Valid signature/proof, permitted suite, key validity/rotation/revocation handled |
| Schema and semantics | Approved schema/version; each claim mapped to a defined evidence category and limitation |
| Temporal/status | Issuance/expiry and revocation/suspension/status checked with `status_as_of`; unknown material status fails closed |
| Presentation integrity | Correct audience, nonce, challenge, expiry, request correlation, holder binding, and replay rejection |
| Subject match | Registration identifier, legal name, and other corroborating attributes match the exact CIF/entity |
| Representative binding | Holder/legal/authorized representative relationship and transaction scope independently established as required |
| Freshness/corroboration | Meets claim-specific age rules and agrees with current registry/KYB evidence or enters conflict handling |

## Outcomes and reliance

- **Verified:** all required checks pass for the enumerated claims only.
- **Verified with limitations:** named checks pass but scope, freshness, coverage, or corroboration limits remain; authorized reviewer decides permitted reliance.
- **Not verified:** any required check fails, evidence is unavailable/conflicted, or status is unknown where fail-closed applies.
- **Not applicable:** no approved credential journey or the claim is outside the approved use case.

A valid enterprise VC does not by itself prove repayment capacity, complete ownership/UBO, absence of sanctions/AML risk, legal enforceability, or current existence beyond its signed scope/status timestamp.

## Receipt and fallback

Store the verification ID, issuer DID, schema/trust/proof versions, itemized results, claim identifiers or permitted values, subject/representative binding result, status and verification timestamps, nonce/audience reference, limitations, reviewer action, and permitted hash/receipt. Avoid raw VC/VP storage unless specifically approved.

Retain registry, original-document, notarized/legalized where applicable, and manual verification paths. Offline verification requires separately approved signed trust/status envelopes, bounded validity, visible snapshot age, and post-reconnection refresh; offline proof success is not current registry status.

Monitor credential expiry/status changes, issuer/key compromise, trust-list/schema changes, wallet incompatibility, and representative revocation. Trigger review only where the case relied on the affected claim.
