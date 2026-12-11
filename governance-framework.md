# Enterprise Data Governance Framework

## 1. Purpose

Establish a repeatable operating model for governing critical enterprise data throughout its lifecycle. The framework connects business accountability, data definitions, classification, protection, quality and issue management.

## 2. Outcomes

- A trusted inventory of critical data elements.
- Consistent business definitions and classification decisions.
- Named business accountability and operational stewardship.
- Risk-proportionate handling and access requirements.
- Measurable data quality expectations.
- Traceable decisions, exceptions and remediation.

## 3. Governance principles

1. **Business ownership:** the business is accountable for the meaning, use and quality of its data.
2. **Single, agreed definition:** critical terms have documented definitions and approved values.
3. **Minimum necessary access:** access is granted according to role, purpose and need.
4. **Protect throughout the lifecycle:** safeguards apply at collection, storage, use, transfer, retention and disposal.
5. **Quality is measurable:** critical data has defined rules, thresholds and issue owners.
6. **Evidence-based decisions:** classification, access exceptions and remediation are recorded.
7. **Proportionate controls:** protection reflects sensitivity, criticality, context and potential impact.

## 4. Scope

This example covers six fictional business domains:
- Human Resources
- Private Wealth
- Legal & Compliance
- Institutional Markets
- Finance
- Information Technology

The framework applies to structured and unstructured information, including records held in business applications, collaboration platforms, databases, file repositories and approved third-party services.

## 5. Roles and responsibilities

| Role | Accountability |
|---|---|
| Executive sponsor | Sets direction, resolves cross-functional barriers and supports funding |
| Data Governance Council | Approves standards, resolves ownership disputes and reviews material issues |
| Data Owner | Accountable for definition, classification, permitted use, quality expectations and access decisions |
| Data Steward | Maintains metadata, coordinates quality checks and tracks issues on behalf of the owner |
| Data Custodian / IT | Implements technical storage, access, backup, logging and protection controls |
| Privacy / Legal | Advises on privacy obligations, lawful purpose, notices, retention and data-subject requirements |
| Information Security | Advises on threat exposure, security controls, incident handling and risk acceptance |
| Data Consumer | Uses data only for approved purposes and reports defects or suspected misuse |

**Decision rights:** Data Owners approve business definitions and proposed classifications. Privacy, Legal and Information Security provide specialist review where personal, regulated or security-sensitive data is involved. The Governance Council resolves material disputes and approves enterprise-wide standards.

## 6. Data governance lifecycle

### 6.1 Discover and inventory
Identify data domains, business processes, systems of record, integrations, third parties and material data flows. Record the business purpose and accountable owner.

### 6.2 Define and identify CDEs
A Critical Data Element is a data element whose poor quality, unavailability, misuse, unauthorised disclosure or unauthorised alteration could materially affect business operations, customers, financial reporting, legal obligations, regulatory outcomes or risk management.

Prioritise an element as a CDE when one or more of the following apply:
- it supports a critical business process or decision;
- it is used in financial, regulatory or management reporting;
- it identifies an individual or enables identity verification;
- it supports legal, contractual or regulatory obligations;
- it is needed for security, access control or incident investigation; or
- errors could create material customer, operational or reputational harm.

### 6.3 Classify
Assess confidentiality, integrity and availability impact. Consider direct identifiers, sensitivity, aggregation, linkability, jurisdiction, contractual commitments and business criticality. Record the rationale and approval.

### 6.4 Assign accountability
Assign one accountable Data Owner and at least one operational Data Steward. Identify the system custodian separately; technical custody does not transfer business ownership.

### 6.5 Define controls
Specify approved purpose, access roles, sharing constraints, encryption expectations, logging, retention authority and secure disposal. Controls must be validated against actual architecture and obligations.

### 6.6 Measure quality
Define quality dimensions and rules for CDEs. Assign a rule owner, measurement frequency, threshold, escalation path and remediation target.

### 6.7 Manage issues and exceptions
Log data defects, unauthorised use, missing metadata and control gaps. Rate impact, assign an accountable owner, set due dates and retain closure evidence. Exceptions must be documented, time-bound and approved by the appropriate risk owner.

### 6.8 Review and improve
Review CDEs and classifications at least annually in this example, and sooner following material changes such as a new use, system migration, acquisition, incident, new third-party sharing arrangement or regulatory change. The actual review cadence should be risk-based and approved.

## 7. Minimum metadata standard

Each CDE record should include:
- unique identifier and business domain;
- element name and plain-language definition;
- business purpose and criticality rationale;
- personal / sensitive data indicator;
- classification and classification rationale;
- authoritative source system;
- Data Owner and Data Steward;
- approved users or access roles;
- sharing restrictions;
- retention authority or schedule reference;
- quality rule references;
- review date, status and approval evidence.

Do not place real personal data, credentials, security secrets or confidential system details in a public data catalogue.

## 8. Data quality dimensions

| Dimension | Meaning | Example measure |
|---|---|---|
| Completeness | Required values are present | % of mandatory fields populated |
| Accuracy | Values correctly represent the real-world subject | % passing verified sample checks |
| Validity | Values conform to format and business rules | % passing format/domain checks |
| Consistency | Values agree across approved sources | Number of unresolved cross-system conflicts |
| Timeliness | Data is available within the required time | % refreshed within agreed SLA |
| Uniqueness | Duplicate records are controlled | Duplicate rate per key |

## 9. Governance operating rhythm

| Activity | Suggested cadence | Participants |
|---|---|---|
| CDE / classification review | Annual and on material change | Owner, Steward, Privacy, Security |
| Critical data quality review | Monthly | Owner, Steward, data operations |
| Governance Council | Quarterly | Executive sponsor, domain owners, control functions |
| Access recertification | Risk-based; at least per approved access standard | Owner, application owner, Security |
| Vendor data-sharing review | At onboarding and risk-based thereafter | Vendor owner, Privacy, Security, Procurement |
| Issue and exception review | Monthly; critical issues more frequently | Issue owners, relevant control functions |

These are proposed portfolio defaults, not universal regulatory requirements.

## 10. RACI summary

R = Responsible, A = Accountable, C = Consulted, I = Informed.

| Activity | Data Owner | Steward | IT Custodian | Privacy / Legal | InfoSec | Council |
|---|---:|---:|---:|---:|---:|---:|
| Define business meaning | A | R | C | C | I | I |
| Identify CDEs | A | R | C | C | C | I |
| Approve classification | A | R | C | C | C | I |
| Implement technical controls | C | I | A/R | C | C | I |
| Define quality rules | A | R | C | I | I | I |
| Resolve material disputes | C | C | C | C | C | A/R |
| Track data issues | A | R | R | C | C | I |

## 11. Metrics for management reporting

- % of identified CDEs with an approved owner and steward.
- % of CDEs with a documented classification rationale.
- % of CDEs with at least one measurable quality rule.
- Number of overdue high-risk data issues.
- % of material classification reviews completed on time.
- Number and age of active classification exceptions.
- Data quality pass rate by domain and rule.
- Number of unapproved data-sharing arrangements identified.

Metrics should include clear numerator, denominator, scope and reporting period. Avoid reporting a percentage without explaining what it measures.

## 12. Implementation sequence

**First 30 days:** confirm scope, stakeholders, data domains and decision rights; agree metadata fields and classification levels.

**Days 31–60:** identify and prioritise CDEs; assign owners and stewards; complete initial classification and rationale.

**Days 61–90:** define quality rules, handling requirements and issue workflow; pilot with one domain; report coverage and gaps.

**After 90 days:** expand by risk and value, automate repeatable checks and review the operating model based on findings.
