# TSG 360 EMI — Testing Strategy
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 3 of 10

---

## Overview

Given the regulated nature of the TSG 360 EMI platform — where errors in reconciliation, safeguarding calculations, or FCA reporting carry direct legal consequences — quality assurance is treated as a first-class engineering discipline, not a final phase. Testing is embedded throughout the development lifecycle, with clear coverage targets, ownership, and sign-off gates at every stage.

---

## Coverage Targets

| Module Category | Unit Test Coverage | Notes |
|---|---|---|
| PS25/12 Compliance Modules | 90% minimum | Daily reconciliation, safeguarding, FCA returns, audit packs |
| All other modules | 80% minimum | Onboarding, risk scoring, wallet detection, governance hub |
| Financial calculation logic | 100% mandatory | Any code that computes monetary values, balances, or FCA figures |

---

## Testing Levels

### 1. Unit Testing
**Owner:** SEQATO Development Team
**When:** Written alongside every feature (test-first approach where applicable)

Unit tests validate the smallest testable units of the system — individual functions, methods, and classes — in complete isolation from external dependencies. All external calls (databases, APIs, payment schemes) are mocked.

Key focus areas:
- All financial calculation logic (safeguarding amounts, reconciliation totals, FCA report figures) — **100% coverage mandatory**
- Business rule validation (risk scoring logic, onboarding decision rules, AML detection thresholds)
- Data transformation and mapping functions (scheme data parsing, ledger entry construction)
- Edge cases: zero-value transactions, FX rounding, duplicate events, missing fields

**Tooling:** JUnit / Jest (per tech stack), Mockito / equivalent mocking framework, coverage reports enforced in CI/CD pipeline

---

### 2. Integration Testing
**Owner:** SEQATO Development Team
**When:** After each module is feature-complete, before merging to main branch

Integration tests validate that components work correctly together — including real database interactions, inter-service communication, and external API integrations (payment schemes, FCA reporting endpoints).

Key focus areas:
- End-to-end reconciliation flows: transaction ingestion → scheme matching → ledger posting → safeguarding account update
- KYC/KYB onboarding pipeline: document upload → AI extraction → background check → risk score assignment
- AML event chain: transaction detection → network analysis → alert generation → compliance team notification
- Payment scheme integrations: Visa, Mastercard, Faster Payments, SEPA data ingestion and parsing
- Database transaction integrity: ACID compliance under concurrent write scenarios

**Tooling:** TestContainers (real database in test), WireMock (external API simulation), Postman/Newman for API contract testing

---

### 3. Functional Testing
**Owner:** SEQATO QA Team
**When:** After integration testing passes, before SIT entry

Functional tests validate the platform against defined business requirements — confirming that every feature behaves exactly as specified from a user perspective, without concern for internal implementation.

Key focus areas:
- PS25/12 compliance workflows: daily reconciliation produces correct output, monthly FCA return matches expected format, annual audit pack is complete
- Safeguarding breach predictor: correct alerts generated when liquidity thresholds are crossed
- Merchant risk scoring: risk band assigned correctly based on transaction behaviour changes
- Onboarding journey: correct outcome (approve / reject / refer) for defined test personas
- Role-based access: users only see and can action what their role permits
- Negative scenarios: system handles invalid data, failed payments, and scheme outages gracefully

**Tooling:** Cucumber / BDD framework (test cases written in plain English, executable by QA), regression suite maintained across all sprints

---

### 4. System Integration Testing (SIT)
**Owner:** SEQATO (full ownership)
**When:** After functional testing sign-off; in the dedicated SIT environment

SIT validates the complete, integrated platform as a whole — end-to-end, across all modules, against production-equivalent data volumes and configurations. This is SEQATO's final quality gate before handover.

Key focus areas:
- Full end-to-end journeys: merchant onboarded → transactions processed → reconciled → safeguarding checked → FCA report generated
- Cross-module interactions: risk score changes triggering monitoring frequency updates; safeguarding breach prediction affecting governance hub alerts
- Performance under load: reconciliation of 50,000+ transactions overnight, concurrent user access, FCA report generation at scale
- Data integrity across module boundaries: no data loss or corruption across service calls
- Failure scenarios: what happens when a payment scheme is unavailable, when FX data is delayed, when a safeguarding account update fails

**SIT Entry Criteria:** All functional tests passing; no open Critical or High defects
**SIT Exit Criteria:** All SIT test cases executed; no open Critical defects; all High defects resolved or risk-accepted with TSG sign-off

---

### 5. User Acceptance Testing (UAT)
**Owner:** TSG (primary); SEQATO (support)
**When:** After SIT sign-off; in the UAT environment using TSG-provided test data

UAT is TSG's opportunity to validate the platform against real business scenarios before go-live. SEQATO supports UAT by providing test scripts, a dedicated defect triage resource, and rapid fix cycles for any issues raised.

SEQATO's UAT support commitments:
- Provide structured UAT test scripts covering all modules and PS25/12 compliance flows
- Dedicated triage resource available during UAT to classify and prioritise defects within 4 business hours
- Critical and High defects fixed and re-deployed to UAT within agreed SLA
- Daily defect status report shared with TSG during the UAT period
- UAT sign-off document prepared by SEQATO for TSG formal approval

**UAT Entry Criteria:** SIT signed off by SEQATO; UAT environment provisioned with TSG test data
**UAT Exit Criteria:** TSG formal sign-off; no open Critical defects; all PS25/12 compliance scenarios passed

---

## Quality Gates Summary

| Gate | Owner | Blocks |
|---|---|---|
| Unit coverage threshold met | SEQATO Dev | Code merge to main |
| Integration tests passing | SEQATO Dev | Feature release to QA |
| Functional test sign-off | SEQATO QA | SIT entry |
| SIT exit criteria met | SEQATO | UAT entry |
| UAT sign-off | TSG | Production deployment |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
