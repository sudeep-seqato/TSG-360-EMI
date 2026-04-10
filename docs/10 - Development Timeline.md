# TSG 360 EMI — Development Timeline
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 10 of 10

---

## Overview

The development plan is structured across three phases, with **PS25/12 compliance features treated as the highest priority** throughout. The FCA PS25/12 regulation comes into effect on **7th May 2026** — this is a non-negotiable hard deadline that drives the entire Phase 1 schedule.

- **Development start:** 1st April 2026
- **PS25/12 go-live deadline:** 7th May 2026 (5 weeks + 2 days)
- **Weekly delivery:** Every Friday — demo + delivery report shared with TSG
- **Weekly delivery rhythm:** All sprints are 1-week sprints with Friday deliveries

---

## Team Composition (Scaled)

| Role | Count | Responsibility |
|---|---|---|
| Dev Lead / Architect | 1 | Technical decisions, architecture oversight, cross-team coordination |
| Java Backend Developers | 3 | PS25/12 Engine, Reconciliation, Safeguarding, FCA Reporting |
| Python / AI Engineers | 2 | Safeguarding Predictor, KYC/KYB Engine, AML Detection, Merchant Risk |
| Node.js / TypeScript Developer | 1 | Governance Service, Analytics API, lighter orchestration |
| React / TypeScript Frontend Developer | 1 | All compliance dashboards, admin portal, audit trail UI |
| DevOps Engineer | 1 | Kubernetes, CI/CD, environments, monitoring, deployments |
| QA Lead | 1 | Test strategy, SIT ownership, UAT support coordination |
| QA Engineer | 1 | Test execution, automation, defect tracking |
| Scrum Master | 1 | Ceremony facilitation, impediment removal, weekly delivery coordination |
| **Total** | **12** | |

---

---

# Phase 1 — PS25/12 Compliance Features
**Target: Production Go-Live by 7th May 2026**
**Duration: 5 weeks (1st April — 7th May 2026)**

All 12 PS25/12 compliance modules are developed, tested, and deployed in this phase. PS25/12 features take absolute priority — no other development begins until these are green.

---

## Week 1 — Foundation Sprint (1 Apr – 4 Apr)
**Weekly Delivery #1 — Friday 4th April**

| Activity | Owner | Output |
|---|---|---|
| Provision cloud infrastructure (Kubernetes cluster, networking, storage) | DevOps | Live Dev environment |
| Set up CI/CD pipeline (GitHub Actions + ArgoCD) | DevOps | Automated build-test-deploy to Dev |
| Configure API Gateway (Kong) + Keycloak (auth) | DevOps | Auth working end-to-end |
| Initialise PostgreSQL schema + Kafka topics | Java Dev 1 | Core data model in place |
| Set up SIT and UAT environments (IaC via Terraform) | DevOps | All 3 environments provisioned |
| Dev environment onboarding for all team members | Dev Lead | All developers productive |
| Agree API contracts and OpenAPI specs for all PS25/12 services | Dev Lead | Specs signed off |

**Delivery:** Infrastructure demo + CI/CD pipeline walkthrough

---

## Week 2 — PS25/12 Core Financial Engine (7 Apr – 11 Apr)
**Weekly Delivery #2 — Friday 11th April**

| Module | Owner | Dev Start | Dev Complete |
|---|---|---|---|
| Daily Safeguarding Reconciliation Engine | Java Dev 1 + 2 | 7 Apr | 11 Apr |
| Multi-Scheme Reconciliation AI (Visa / MC / FPS / SEPA adapters) | Java Dev 3 | 7 Apr | 11 Apr |
| Safeguarding Account Balance Tracker | Java Dev 1 | 7 Apr | 11 Apr |
| Kafka event pipeline (transaction ingestion → reconciliation) | Java Dev 2 | 7 Apr | 11 Apr |
| Compliance Dashboard — skeleton UI + auth | React Dev | 7 Apr | 11 Apr |

**Delivery:** Live demo — transaction ingested, reconciled, safeguarding balance updated

---

## Week 3 — FCA Reporting + AI Breach Predictor (14 Apr – 18 Apr)
**Weekly Delivery #3 — Friday 18th April**

| Module | Owner | Dev Start | Dev Complete |
|---|---|---|---|
| Monthly FCA Safeguarding Returns generator | Java Dev 3 | 14 Apr | 18 Apr |
| Annual Safeguarding Audit Pack generator | Java Dev 3 | 14 Apr | 18 Apr |
| Enhanced Books & Records module | Java Dev 1 | 14 Apr | 18 Apr |
| Real-Time Safeguarding Breach Predictor (AI model + API) | Python Dev 1 | 14 Apr | 18 Apr |
| Compliance Dashboard — reconciliation view + breach alerts | React Dev | 14 Apr | 18 Apr |

**Delivery:** Live demo — FCA return generated, breach alert triggered, dashboard showing live status

---

## Week 4 — Remaining PS25/12 Features + SIT Begins (21 Apr – 25 Apr)
**Weekly Delivery #4 — Friday 25th April**

| Module | Owner | Dev Start | Dev Complete |
|---|---|---|---|
| Unallocated / Unidentified Funds Handler | Java Dev 2 | 21 Apr | 23 Apr |
| 3rd Party Due Diligence Management | Node Dev | 21 Apr | 23 Apr |
| Insurance / Guarantee Compliance Checks | Java Dev 1 | 21 Apr | 23 Apr |
| Acknowledgement Letter Management | Node Dev | 21 Apr | 24 Apr |
| Safeguarding Resolution Pack | Java Dev 3 | 21 Apr | 24 Apr |
| Safeguarding Policies & Procedures Repository | Node Dev | 22 Apr | 25 Apr |
| Governance, MI & Oversight Dashboards | React Dev + Java Dev 2 | 21 Apr | 25 Apr |

**SIT begins 21st April** for all Week 2 and Week 3 deliverables (QA Lead + QA Engineer)

**Delivery:** Full PS25/12 feature set demo + SIT Week 1 report

---

## Week 5 — SIT Completion + UAT (28 Apr – 2 May)
**Weekly Delivery #5 — Friday 2nd May**

| Activity | Owner | Dates |
|---|---|---|
| SIT — remaining PS25/12 modules (Week 4 deliverables) | QA Lead + QA Engineer | 28 Apr – 30 Apr |
| SIT defect fixes — all Critical and High issues resolved | Dev team | 28 Apr – 1 May |
| SIT sign-off by SEQATO QA Lead | QA Lead | 1 May |
| UAT begins — TSG team runs compliance scenarios | TSG (SEQATO support) | 28 Apr |
| SEQATO provides UAT test scripts for all 12 PS25/12 modules | QA Lead | 28 Apr |
| Daily defect triage during UAT | QA Lead + Dev Lead | 28 Apr onwards |

**Delivery:** SIT sign-off report + UAT status report (defects raised, resolved, outstanding)

---

## Week 6 — UAT Sign-off + Production Go-Live (5 May – 7 May)
**Weekly Delivery #6 — Wednesday 7th May (Go-Live Day)**

| Activity | Owner | Date |
|---|---|---|
| UAT completion — all PS25/12 scenarios passed | TSG | 5 May |
| UAT sign-off document signed by TSG | TSG + SEQATO | 5 May |
| Production deployment — Blue-Green for all PS25/12 modules | DevOps | 6 May |
| Post-deployment health checks (automated + manual) | DevOps + QA | 6 May |
| Smoke tests in production | QA Lead | 6 May |
| **PS25/12 PRODUCTION GO-LIVE** | All | **7 May 2026** |

---

## Phase 1 — Module Summary Table

| PS25/12 Module | Dev Start | Dev Complete | SIT Start | SIT Complete | UAT Start | UAT Complete | Go-Live |
|---|---|---|---|---|---|---|---|
| Daily Safeguarding Reconciliation | 7 Apr | 11 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Multi-Scheme Reconciliation AI | 7 Apr | 11 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Safeguarding Account Balance Tracker | 7 Apr | 11 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Monthly FCA Safeguarding Returns | 14 Apr | 18 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Annual Safeguarding Audit Pack | 14 Apr | 18 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Enhanced Books & Records | 14 Apr | 18 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Real-Time Safeguarding Breach Predictor | 14 Apr | 18 Apr | 21 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Unallocated / Unidentified Funds Handler | 21 Apr | 23 Apr | 24 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| 3rd Party Due Diligence Management | 21 Apr | 23 Apr | 24 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Insurance / Guarantee Compliance Checks | 21 Apr | 23 Apr | 24 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Acknowledgement Letter Management | 21 Apr | 24 Apr | 25 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Safeguarding Resolution Pack | 21 Apr | 24 Apr | 25 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Safeguarding Policies Repository | 22 Apr | 25 Apr | 25 Apr | 1 May | 28 Apr | 5 May | **7 May** |
| Governance MI & Oversight Dashboards | 21 Apr | 25 Apr | 25 Apr | 1 May | 28 Apr | 5 May | **7 May** |

---

---

# Phase 2 — Core Platform Modules
**Duration: 8th May 2026 — 30th June 2026**

Following PS25/12 go-live, development continues across the remaining core platform modules. All Phase 2 modules run in parallel streams to maximise delivery speed.

---

## EMI Onboarding Module (KYC/KYB Engine)

| Phase | Start | Complete |
|---|---|---|
| Development | 8 May | 29 May |
| SIT | 27 May | 5 Jun |
| UAT | 8 Jun | 19 Jun |
| **Go-Live** | | **22 Jun 2026** |

**Key deliverables:** AI-powered document extraction, KYC/AML provider integration, risk score assignment, self-service merchant portal, onboarding decision workflow

---

## Wallet Network Risk Detection (AML Engine)

| Phase | Start | Complete |
|---|---|---|
| Development | 8 May | 29 May |
| SIT | 27 May | 5 Jun |
| UAT | 8 Jun | 19 Jun |
| **Go-Live** | | **22 Jun 2026** |

**Key deliverables:** Real-time transaction network analysis, behavioural pattern detection, AML alert queue, case management workflow

---

## Merchant Business Model Risk Analyser

| Phase | Start | Complete |
|---|---|---|
| Development | 18 May | 5 Jun |
| SIT | 3 Jun | 12 Jun |
| UAT | 15 Jun | 26 Jun |
| **Go-Live** | | **29 Jun 2026** |

**Key deliverables:** Deterministic + AI scoring framework, risk band assignment, automated monitoring frequency adjustment, merchant risk dashboard

---

---

# Phase 3 — Advanced & Commercial Features
**Duration: 1st July 2026 — 21st September 2026**

Phase 3 delivers the platform's commercial intelligence and AI assistant features — the Platinum-tier differentiators.

---

## Upsell & Churn Analytics Engine

| Phase | Start | Complete |
|---|---|---|
| Development | 1 Jul | 25 Jul |
| SIT | 23 Jul | 1 Aug |
| UAT | 4 Aug | 14 Aug |
| **Go-Live** | | **17 Aug 2026** |

**Key deliverables:** Customer churn prediction model, upsell opportunity identification, personalised recommendation engine, sales team alert dashboard

---

## Compliance Co-Pilot (AI Chatbot)

| Phase | Start | Complete |
|---|---|---|
| Development | 1 Jul | 25 Jul |
| SIT | 23 Jul | 1 Aug |
| UAT | 4 Aug | 14 Aug |
| **Go-Live** | | **17 Aug 2026** |

**Key deliverables:** Policy Q&A chatbot, regulatory update notifications, natural language compliance queries, integration with Policies Repository

---

## Channel Analytics

| Phase | Start | Complete |
|---|---|---|
| Development | 3 Aug | 28 Aug |
| SIT | 26 Aug | 4 Sep |
| UAT | 7 Sep | 18 Sep |
| **Go-Live** | | **21 Sep 2026** |

**Key deliverables:** Channel performance dashboards, transaction volume analytics, customer journey tracking, executive reporting suite

---

---

# Weekly Delivery Schedule Summary

| Week | Dates | Delivery |
|---|---|---|
| Week 1 | 1–4 Apr | Infrastructure + CI/CD pipeline demo |
| Week 2 | 7–11 Apr | Reconciliation engine + safeguarding balance tracker |
| Week 3 | 14–18 Apr | FCA reporting + breach predictor + dashboard |
| Week 4 | 21–25 Apr | Remaining PS25/12 features + SIT Week 1 report |
| Week 5 | 28 Apr–2 May | SIT sign-off + UAT launch + daily defect reports |
| Week 6 | 5–7 May | UAT sign-off + **PS25/12 PRODUCTION GO-LIVE** |
| Week 7–10 | 8 May–5 Jun | Phase 2 development — Onboarding + AML + Risk |
| Week 11–14 | 8–30 Jun | Phase 2 SIT + UAT + go-live |
| Week 15–19 | 1 Jul–1 Aug | Phase 3 development — Analytics + Co-Pilot |
| Week 20–24 | 4 Aug–21 Sep | Phase 3 SIT + UAT + go-live |

*Weekly delivery reports are shared every Friday with TSG, covering: features delivered, test results, defects raised/resolved, next week plan, and any risks or blockers.*

---

# Key Assumptions

1. **Proposal accepted by 31st March 2026** — development can begin 1st April as planned
2. **TSG provides test data for UAT by 25th April** — required for UAT to start on schedule
3. **Payment scheme credentials available by 7th April** — needed for Visa/MC/FPS/SEPA adapter integration
4. **FCA reporting API access confirmed by 14th April** — required for FCA return submission testing
5. **TSG compliance team available for UAT from 28th April** — UAT is TSG-owned
6. **No scope changes to PS25/12 features during Phase 1** — any scope change risks the May 7 deadline
7. **Open source component licence review completed in Week 1** — no late licence blockers

---

# Risk Register

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| PS25/12 scope creep delays go-live | Medium | Critical | Strict change freeze on PS25/12 scope from April 7 onwards |
| Payment scheme integration delays | Medium | High | Parallel development with WireMock stubs; real integration in Week 3 |
| UAT defects require re-work beyond May 5 | Low | Critical | Daily defect triage; critical fixes deployed to UAT within 24hrs |
| Team member unavailability | Low | Medium | Cross-training across Java and Python streams; Dev Lead is backup |
| FCA API access delayed | Low | High | Pre-generate FCA report format offline; integrate when access available |
| Open source licence issue discovered late | Low | Medium | Full licence audit completed in Week 1 before any code is written |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
