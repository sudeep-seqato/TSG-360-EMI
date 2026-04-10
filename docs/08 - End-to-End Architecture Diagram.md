# TSG 360 EMI — End-to-End Architecture Diagram
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 8 of 10

---

## Overview

The end-to-end architecture diagram presents a mid-level view of the complete 360 EMI platform, organised as seven horizontal layers. Each layer contains the named services, engines, and infrastructure components responsible for that concern. The diagram is consistent with the layered design principles established in Section 6.

**Diagram files:**
- `diagrams/diagram4-architecture.excalidraw` — editable Excalidraw file
- `diagrams/diagram4-architecture.png` — high-resolution PNG for embedding in presentations

---

## Architecture Layers — Component Detail

### ① Presentation Layer
| Component | Purpose |
|---|---|
| React / TypeScript Web App | Single-page application; role-based rendering for all user types |
| Compliance Dashboard | Real-time view of safeguarding positions, reconciliation status, and breach alerts |
| Admin Portal | Platform administration — tenant management, user roles, system config |
| Audit Trail Viewer | Immutable log viewer for FCA audit evidence; filterable by date, user, event type |

---

### ② API Gateway Layer
| Component | Purpose |
|---|---|
| Kong Gateway | Central API routing, load balancing, request transformation |
| WAF | Web Application Firewall — blocks malicious traffic before it reaches services |
| Rate Limiter & DDoS Protection | Prevents API abuse; protects platform availability |
| OAuth 2.0 / JWT Auth | Validates all authentication tokens before routing requests |
| API Versioning | Ensures backward compatibility as modules are updated |

---

### ③ Application Services Layer
| Component | Purpose |
|---|---|
| Onboarding Service | Orchestrates the merchant/customer onboarding workflow end-to-end |
| Reconciliation Service | Coordinates daily reconciliation runs across all payment schemes |
| Risk Scoring Service | Routes and aggregates risk assessment requests to domain engines |
| Reporting Service | Generates FCA returns, audit packs, and on-demand compliance reports |
| Governance Service | Manages policies, acknowledgement letters, and 3rd party due diligence workflows |
| Analytics Service | Surfaces upsell, churn, and channel analytics to the presentation layer |

---

### ④ Domain / AI Services Layer
| Component | Purpose |
|---|---|
| PS25/12 Compliance Engine | Enforces all 12 FCA PS25/12 compliance workflows; central orchestrator |
| Safeguarding Predictor (AI) | Forecasts safeguarding shortfalls using transaction flows, FX rates, and settlement cycles |
| KYC/KYB Engine (AI) | Extracts and validates identity data from documents; drives onboarding decisions |
| AML Detection Engine | Analyses transaction network patterns to detect money laundering signals |
| Merchant Risk Analyser (AI) | Scores merchants using deterministic rules + AI-derived signals; assigns risk bands |
| Upsell & Churn Analytics (AI) | Identifies revenue opportunities and churn risk from transaction behaviour |

---

### ⑤ Data Layer
| Component | Purpose |
|---|---|
| PostgreSQL (Transactional DB) | ACID-compliant relational database for all financial records and audit events |
| Redis (Cache) | High-speed cache for risk scores, FX rates, and session data |
| Apache Kafka (Event Stream) | Durable event backbone for all inter-service async communication |
| S3 / Blob (Documents & Audit) | Stores uploaded documents, generated FCA audit packs, and reconciliation evidence |

---

### ⑥ Integration Layer
| Component | Purpose |
|---|---|
| Visa / MC Adapter | Ingests and normalises Visa and Mastercard scheme transaction files |
| Faster Payments Adapter | Handles UK Faster Payments transaction data and settlement notifications |
| SEPA Adapter | Processes SEPA (European) payment scheme data for cross-border EMIs |
| FCA Reporting API | Submits monthly FCA Safeguarding Returns in the required regulatory format |
| KYC / AML Provider | Third-party identity verification and sanctions screening integration |
| FX Rate Feed | Real-time and historical exchange rate data for safeguarding calculations |

---

### ⑦ Security & Infrastructure Layer
| Component | Purpose |
|---|---|
| Kubernetes | Container orchestration — scaling, health checking, and self-healing of all services |
| HashiCorp Vault | Centralised secrets management — API keys, DB credentials, encryption keys |
| SIEM (Monitoring) | Aggregates logs across all layers; real-time threat detection and alerting |
| Terraform (IaC) | All infrastructure defined as versioned, auditable code |
| ArgoCD (GitOps) | Declarative, Git-driven deployment of all Kubernetes workloads |

---

## Key Architectural Properties

| Property | How It Is Achieved |
|---|---|
| No single point of failure | All stateless services run with minimum 2 replicas; auto-failover via Kubernetes |
| Zero secrets in code | All credentials managed by HashiCorp Vault; injected at runtime |
| Full audit trail | Kafka event log + PostgreSQL audit records cover every state change |
| Scheme-agnostic | Each payment scheme has its own adapter — adding a new scheme requires no platform changes |
| AI-isolated | All AI models run in dedicated domain service containers — swappable without affecting other layers |
| FCA-ready by design | PS25/12 Engine is a first-class component at the core of the domain layer, not a bolt-on |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
