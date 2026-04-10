# TSG 360 EMI — Non-Functional Requirements (NFR)
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 5 of 10

---

## Overview

Non-functional requirements define the quality characteristics the TSG 360 EMI platform must meet — beyond what it does, they define how well it does it. For a regulated FCA platform, NFRs are not aspirational targets; they are binding commitments that underpin the platform's ability to meet its PS25/12 obligations and serve EMI clients reliably.

---

## 1. Performance

*Performance targets are tiered by the criticality and nature of each operation.*

| Operation Type | Examples | Target |
|---|---|---|
| Real-time APIs | Safeguarding breach alerts, fraud detection, risk score queries | P95 < 500ms |
| Standard APIs | Onboarding status, dashboard data, merchant profiles, search | P95 < 1 second |
| Transactional writes | Transaction ingestion, reconciliation entries, event logging | P99 < 2 seconds |
| Batch processing | Overnight reconciliation, monthly FCA return generation, audit pack | Throughput: 100,000 transactions/hour minimum |
| Report generation | On-demand FCA reports, safeguarding summaries | < 30 seconds for reports covering 30 days of data |

All performance targets are measured under **normal load** (defined as average daily transaction volume). Load testing will establish peak capacity headroom of at least **3x normal load** before production go-live.

---

## 2. Availability

| Metric | Target |
|---|---|
| Platform availability (overall) | **99.95%** (~4.4 hours downtime/year) |
| PS25/12 compliance modules | **99.95%** — daily reconciliation must not be missed |
| Planned maintenance windows | Outside UK business hours; minimum 5 business days notice to TSG |
| Unplanned downtime recovery | PS25/12 modules: RTO < 1 hour; All others: RTO < 4 hours |
| Health check monitoring | Continuous, 24/7 — automated alerts within 60 seconds of degradation |

Availability is measured monthly and reported to TSG. Any month below 99.95% triggers a formal incident review.

---

## 3. Scalability

| Dimension | Requirement |
|---|---|
| EMI client tenants | Platform must support up to 500 concurrent EMI clients without architectural changes |
| Transaction volume | Must handle 1 million transactions per day per tenant at peak |
| Concurrent users | Support 500 concurrent active users per tenant without performance degradation |
| Data growth | Database designed to scale to 5 years of transaction history without re-architecture |
| Horizontal scaling | All services scale horizontally — adding instances, not bigger servers |
| Auto-scaling | Kubernetes HPA (Horizontal Pod Autoscaler) configured for all stateless services; scales up within 2 minutes of load spike |

---

## 4. Security NFRs

| Requirement | Target |
|---|---|
| Authentication response | MFA and login flows complete within 3 seconds |
| Session timeout | Inactive sessions expire after 15 minutes; configurable per EMI client |
| Audit log retention | All audit events retained for minimum 7 years (FCA requirement) |
| Encryption key rotation | Automated key rotation every 90 days; zero downtime during rotation |
| CVE patching SLA | Critical: 24 hours / High: 7 days / Medium: 30 days |
| Penetration test cadence | Pre-go-live + annually in production (as defined in Security Assurance document) |

---

## 5. Auditability & Compliance

| Requirement | Target |
|---|---|
| Audit trail completeness | 100% of state-changing events logged with user, timestamp, before/after values |
| Log immutability | Audit logs write-once; no deletion or modification permitted by any user or process |
| FCA report accuracy | Zero tolerance for calculation errors in any FCA-submitted report |
| Data retention | Financial transaction data retained for 7 years minimum; configurable per jurisdiction |
| GDPR right to erasure | PII erasure requests processed within 30 days; financial records anonymised rather than deleted where retention law applies |
| Reconciliation timeliness | Daily safeguarding reconciliation completed and available by 06:00 UK time each business day |

---

## 6. Maintainability

| Requirement | Target |
|---|---|
| Code coverage | 90% unit test coverage on PS25/12 modules; 80% on all other modules |
| Build time | Full CI pipeline (build + test) completes within 15 minutes |
| Deployment frequency | Platform capable of multiple production deployments per week without instability |
| Mean Time to Recovery (MTTR) | Critical production defects resolved and deployed within 4 hours of identification |
| Technical debt | No new Critical or High SonarQube issues merged to main branch |
| Documentation | All APIs documented via OpenAPI spec; all modules have architecture decision records (ADRs) |
| Monitoring coverage | 100% of services emit health, latency, and error rate metrics to central observability platform |

---

## 7. Usability & Accessibility

| Requirement | Target |
|---|---|
| Browser support | Latest 2 versions of Chrome, Firefox, Edge, Safari |
| Responsive design | Platform usable on desktop and tablet (minimum 768px width) |
| Page load time | Initial page load under 3 seconds on standard broadband |
| Accessibility | WCAG 2.1 Level AA compliance for all user-facing screens |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
