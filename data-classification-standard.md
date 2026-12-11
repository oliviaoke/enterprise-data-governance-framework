# Data Classification Standard (Illustrative)

## 1. Purpose

Provide a consistent method to classify information and define minimum handling expectations. The labels below are an example internal scheme and must be mapped to the organisation's approved policy before use.

## 2. Classification levels

| Level | Description | Illustrative examples | Minimum handling expectations |
|---|---|---|---|
| Public | Approved for unrestricted public release | Published product brochure; public contact details | Integrity review before publication; use approved channels |
| Internal | Routine business information not approved for public release | Internal procedures; non-sensitive operational metrics | Business-approved access; protect against unauthorised alteration or disclosure |
| Confidential | Information that could cause meaningful business, customer, contractual or reputational harm if disclosed | Internal financial forecasts; non-public client service information; employee business contact details | Role-based access; approved storage and sharing; secure transfer; logging where appropriate |
| Sensitive | High-impact personal, financial, legal, security or commercially sensitive information | Government identifiers; account numbers; compensation; legal case details; security investigation records | Strict need-to-know access; strong authentication; encryption in transit and at rest where supported; enhanced monitoring; approved sharing only |
| Restricted | Information where compromise could cause severe harm or enable direct compromise of people, assets or critical services | Authentication secrets; private cryptographic keys; highly sensitive investigation material | Highly restricted privileged access; secrets vault / approved secure storage; strong encryption; access logging and frequent review; no public repository |

## 3. Classification decision factors

Assess:
- confidentiality impact if disclosed;
- integrity impact if altered;
- availability impact if unavailable;
- identifiability and sensitivity of personal information;
- linkability with other datasets;
- legal, regulatory and contractual obligations;
- business criticality and customer impact;
- aggregation and re-identification risk.

Choose the highest level justified by the documented context and approved policy. Do not downgrade information merely because a field is masked in one view if it can be re-identified or linked elsewhere.

## 4. Personal and sensitive data indicators

For this portfolio:
- **PII / personal information:** information about an identifiable individual, directly or indirectly.
- **Sensitive:** information requiring heightened protection due to its nature, impact, context or applicable obligations.
- **Neither:** not personal information and not otherwise designated sensitive in the example context.

These are working labels for the sample. Legal definitions vary by jurisdiction and context. A privacy professional should confirm the applicable definition and treatment.

## 5. Handling requirements

| Control area | Public | Internal | Confidential | Sensitive | Restricted |
|---|---|---|---|---|---|
| Access | Public | Workforce / approved users | Role-based | Need-to-know | Explicitly authorised only |
| External sharing | Approved publication | Approval required | Owner approval and secure channel | Owner + Privacy/Security as applicable | Prohibited unless explicitly approved through formal process |
| Storage | Approved publishing platform | Approved enterprise systems | Approved managed systems | Approved systems with enhanced safeguards | Approved secrets / highly restricted platform |
| Encryption | As appropriate | As appropriate | In transit; at rest per standard | In transit and at rest | Strong approved encryption |
| Logging | Publication controls | As appropriate | Access logging where appropriate | Enhanced access monitoring | Detailed access logging and frequent review |
| Disposal | Remove obsolete copies | Approved disposal | Secure deletion | Verified secure disposal | Controlled destruction / verified sanitisation |

## 6. Classification workflow

1. Identify the data element and business context.
2. Determine whether it identifies or relates to an individual.
3. Assess sensitivity, business criticality and potential impact.
4. Consider linkage, aggregation, legal and contractual requirements.
5. Propose a classification and document the rationale.
6. Obtain Data Owner approval and specialist review where required.
7. Apply labels and handling controls in relevant systems.
8. Review on material change and according to the approved review cadence.

## 7. Exceptions

An exception must include a business justification, data scope, risk assessment, compensating controls, accountable approver, expiry date and review evidence. Exceptions must not silently become permanent operating practice.

## 8. Important note

This standard is a learning artefact. It is not a substitute for an organisation's approved information classification policy, privacy impact assessment, legal advice or security architecture review.
