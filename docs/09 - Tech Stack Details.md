# TSG 360 EMI — Tech Stack Details
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 9 of 10

---

## Overview

The technology stack is selected by layer, with each choice driven by three criteria:
1. **Fit for purpose** — the right language/framework for the job (compliance logic, AI/ML, frontend, infrastructure)
2. **Financial-grade reliability** — proven in regulated financial environments, actively maintained, with commercial support available
3. **Open source safety** — all open source components are vetted for licence compatibility, security track record, and active maintenance

**Language strategy:**
- **Java 17 / Spring Boot 3** — compliance-critical financial services (PS25/12, Reconciliation, Safeguarding, Reporting)
- **Python 3.11** — all AI/ML services (Safeguarding Predictor, KYC/KYB, AML Detection, Merchant Risk, Upsell Analytics)
- **Node.js 20 / TypeScript** — lighter orchestration services (Governance, Analytics API)
- **React 18 / TypeScript** — frontend, all user-facing dashboards

---

## Vetted Column Key

| Symbol | Meaning |
|---|---|
| ✅ | Vetted — actively maintained, permissive licence (MIT/Apache 2.0/BSD), widely adopted in financial services |
| ✅⚠ | Vetted with note — acceptable for use, minor licence or version consideration noted |
| ⚠️ | Review required — licence change or dependency note; commercial alternative recommended |

---

## Layer 1 — Presentation Layer

**Language:** TypeScript | **Framework:** React 18

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| React | 18.x | Core UI framework — component-based, role-based rendering | MIT | ✅ |
| TypeScript | 5.x | Type-safe JavaScript — reduces runtime errors in financial UI | Apache 2.0 | ✅ |
| Vite | 5.x | Build tool — fast bundling and hot reload for development | MIT | ✅ |
| TanStack Query | 5.x | Server state management — caching, background refresh of dashboard data | MIT | ✅ |
| React Router | 6.x | Client-side routing — role-based route protection | MIT | ✅ |
| Tailwind CSS | 3.x | Utility-first CSS — consistent, accessible UI styling | MIT | ✅ |
| Axios | 1.x | HTTP client — standardised API calls with interceptors for auth token injection | MIT | ✅ |
| Recharts | 2.x | Chart library — compliance dashboards, safeguarding position graphs | MIT | ✅ |

---

## Layer 2 — API Gateway Layer

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| Kong Gateway | 3.x | API gateway — routing, rate limiting, load balancing, plugin ecosystem | Apache 2.0 | ✅ |
| Keycloak | 24.x | OAuth 2.0 / OpenID Connect identity provider — SSO, MFA, RBAC token issuance | Apache 2.0 | ✅ |
| Let's Encrypt / cert-manager | Latest | Automated TLS certificate provisioning and renewal | Apache 2.0 | ✅ |
| NGINX Ingress Controller | 1.x | Kubernetes ingress — routes external traffic into the cluster | Apache 2.0 | ✅ |
| ModSecurity (WAF) | 3.x | Open source WAF rules — OWASP Core Rule Set for Kong | Apache 2.0 | ✅ |

---

## Layer 3 — Application Services Layer

**Primary language:** Java 17 LTS / Spring Boot 3 (compliance services)
**Secondary language:** Node.js 20 LTS / TypeScript (lighter services)

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| Java | 17 LTS | Runtime for compliance-critical services — strong typing, mature ecosystem | GPL w/ Classpath Exception | ✅ |
| Spring Boot | 3.x | Application framework — dependency injection, REST APIs, transaction management | Apache 2.0 | ✅ |
| Spring Security | 6.x | Authentication and authorisation within Java services | Apache 2.0 | ✅ |
| Spring Data JPA | 3.x | Database access layer — ORM, repository pattern, ACID transactions | Apache 2.0 | ✅ |
| Hibernate | 6.x | JPA implementation — SQL generation, lazy loading, entity mapping | LGPL 2.1 | ✅⚠ Note: LGPL is acceptable for use as a library dependency |
| Flyway | 9.x | Database migration management — versioned, repeatable schema changes | Apache 2.0 | ✅ |
| MapStruct | 1.x | Compile-time DTO mapping — no reflection overhead in financial data transforms | Apache 2.0 | ✅ |
| Resilience4j | 2.x | Circuit breaker, retry, rate limiter — wraps all external integration calls | Apache 2.0 | ✅ |
| Node.js | 20 LTS | Runtime for Governance and Analytics services | MIT | ✅ |
| Fastify | 4.x | High-performance Node.js HTTP framework for lightweight services | MIT | ✅ |
| Zod | 3.x | TypeScript-first schema validation — validates all API inputs at boundaries | MIT | ✅ |

---

## Layer 4 — Domain / AI Services Layer

**Compliance services:** Java 17 / Spring Boot 3
**AI/ML services:** Python 3.11

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| Python | 3.11+ | Runtime for all AI/ML services — native ML library ecosystem | PSF (permissive) | ✅ |
| FastAPI | 0.110+ | High-performance Python REST framework — async, auto-generates OpenAPI docs | MIT | ✅ |
| Pydantic | 2.x | Data validation for all AI service inputs and outputs | MIT | ✅ |
| scikit-learn | 1.4+ | ML algorithms — merchant risk scoring, churn prediction, anomaly detection | BSD 3-Clause | ✅ |
| pandas | 2.x | Data processing and transformation for reconciliation and analytics | BSD 3-Clause | ✅ |
| NumPy | 1.26+ | Numerical computing — financial calculations, FX rate transformations | BSD 3-Clause | ✅ |
| PyTorch | 2.x | Deep learning framework — AML network detection, KYC document AI models | BSD 3-Clause | ✅ |
| Hugging Face Transformers | 4.x | Pre-trained NLP models — document extraction for KYC/KYB | Apache 2.0 | ✅⚠ Vet specific model licences individually |
| MLflow | 2.x | ML model lifecycle — experiment tracking, model versioning, deployment | Apache 2.0 | ✅ |
| Celery | 5.x | Distributed task queue — async ML inference jobs | BSD 3-Clause | ✅ |

---

## Layer 5 — Data Layer

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| PostgreSQL | 16.x | Primary transactional database — ACID-compliant, proven in financial services | PostgreSQL (permissive) | ✅ |
| PgBouncer | 1.22+ | PostgreSQL connection pooler — prevents connection exhaustion under load | ISC (permissive) | ✅ |
| Redis | 7.x | In-memory cache — risk scores, FX rates, session tokens | BSD 3-Clause | ✅ |
| Apache Kafka | 3.6+ | Distributed event streaming — durable, replayable event backbone | Apache 2.0 | ✅ |
| Schema Registry (Confluent OSS) | 7.x | Kafka message schema enforcement — prevents breaking changes in event contracts | Apache 2.0 | ✅ |
| MinIO | Latest | S3-compatible object storage — documents, audit evidence (self-hosted option) | AGPL 3.0 | ✅⚠ AGPL applies only to distribution; using as internal storage is compliant. AWS S3 / Azure Blob is the cloud alternative |
| Liquibase | 4.x | Alternative DB migration tool (used alongside Flyway for audit schema management) | Apache 2.0 | ✅ |

---

## Layer 6 — Integration Layer

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| Apache Camel | 4.x | Enterprise integration framework — scheme adapters, message routing, transformation | Apache 2.0 | ✅ |
| OpenAPI / Swagger | 3.x | API contract definition for all internal and external service interfaces | Apache 2.0 | ✅ |
| WireMock | 3.x | API mocking for integration tests — simulates payment scheme and FCA API responses | Apache 2.0 | ✅ |
| Jackson | 2.x | JSON serialisation/deserialisation — financial data mapping | Apache 2.0 | ✅ |
| OkHttp | 4.x | HTTP client for external API calls — KYC providers, FX feeds | Apache 2.0 | ✅ |

---

## Layer 7 — Security & Infrastructure Layer

| Technology | Version | Purpose | Licence | Vetted? |
|---|---|---|---|---|
| Kubernetes | 1.29+ | Container orchestration — deployment, scaling, self-healing | Apache 2.0 | ✅ |
| Helm | 3.x | Kubernetes package manager — standardised release packaging | Apache 2.0 | ✅ |
| ArgoCD | 2.x | GitOps continuous deployment — declarative, auditable Kubernetes deployments | Apache 2.0 | ✅ |
| Terraform | 1.7+ | Infrastructure as Code — all cloud/on-premise infrastructure defined as code | BSL 1.1 | ✅⚠ BSL restricts competitive SaaS use of Terraform itself; internal infrastructure use is fully permitted |
| HashiCorp Vault | 1.15+ | Secrets management — API keys, DB credentials, encryption key management | BSL 1.1 | ✅⚠ Same BSL note as Terraform; internal use fully permitted. HCP Vault (managed) is available as commercial alternative |
| Prometheus | 2.x | Metrics collection — service health, latency, error rates | Apache 2.0 | ✅ |
| Grafana | 10.x | Metrics dashboards — operational observability for SRE team | AGPL 3.0 | ✅⚠ AGPL; used as internal monitoring tool, not distributed |
| OpenSearch | 2.x | Log aggregation and search — SIEM foundation (Apache-licensed ELK alternative) | Apache 2.0 | ✅ |
| Trivy | 0.50+ | Container and dependency vulnerability scanning — runs in CI/CD pipeline | Apache 2.0 | ✅ |
| SonarQube Community | 10.x | Static code analysis — enforces quality gates on every pull request | LGPL / proprietary | ✅⚠ Community edition sufficient; Enterprise edition recommended for financial-grade reporting |
| GitHub Actions | N/A | CI/CD orchestration — build, test, deploy pipeline automation | Proprietary (SaaS) | ✅ |
| Docker | 25.x | Container runtime — consistent packaging across all environments | Apache 2.0 | ✅ |

---

## Tech Stack Summary

| Layer | Primary Language | Key Frameworks | Data Store |
|---|---|---|---|
| Presentation | TypeScript | React 18, Tailwind, TanStack Query | — |
| API Gateway | — | Kong, Keycloak, NGINX | — |
| Application Services | Java 17 + Node.js 20 | Spring Boot 3, Fastify | PostgreSQL (via JPA) |
| Domain / AI Services | Java 17 + Python 3.11 | Spring Boot 3, FastAPI, PyTorch, scikit-learn | PostgreSQL, Kafka |
| Data Layer | — | Kafka, PgBouncer, Schema Registry | PostgreSQL, Redis, MinIO |
| Integration | Java 17 | Apache Camel, Resilience4j | Kafka |
| Infrastructure | — | Kubernetes, Terraform, ArgoCD, Vault | — |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
