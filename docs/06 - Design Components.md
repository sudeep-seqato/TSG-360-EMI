# TSG 360 EMI — Design Components
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 6 of 10

---

## Overview

The TSG 360 EMI platform is structured across seven architectural layers, each with a clear responsibility boundary. This separation ensures that concerns such as security, compliance logic, data integrity, and external integrations remain independently testable, deployable, and maintainable. The diagrams accompanying this section illustrate both the layered architecture and the interaction between the platform's eight core modules.

*See: `diagrams/diagram1-layered-architecture.excalidraw` and `diagrams/diagram2-component-breakdown.excalidraw`*

---

## Layer 1 — Presentation Layer

The Presentation Layer is the user-facing surface of the platform, built as a React/TypeScript single-page application with role-based rendering. Compliance officers, risk analysts, finance teams, and administrators each see a tailored interface relevant to their responsibilities — a compliance officer sees reconciliation dashboards and FCA report status, while a risk analyst sees merchant risk scores and AML alert queues. The UI communicates exclusively with the API Gateway layer via HTTPS, with no direct access to backend services. All screens are designed to be audit-friendly — every action visible on screen corresponds to a logged event in the system.

---

## Layer 2 — API Gateway Layer

The API Gateway is the single entry point for all client requests, handling cross-cutting concerns before any request reaches application logic. Kong Gateway manages authentication token validation, rate limiting per client and endpoint, SSL/TLS termination, and request routing to the appropriate downstream service. This layer also enforces API versioning, allowing new module versions to be deployed without breaking existing integrations. By centralising these concerns at the gateway, application services remain lean and focused on business logic. The WAF (Web Application Firewall) sits in front of the gateway, blocking malicious traffic before it reaches the platform.

---

## Layer 3 — Application Layer

The Application Layer contains the platform's REST API services — the orchestrators that receive validated requests from the API Gateway and coordinate the domain services to fulfil them. Key services in this layer include: the Onboarding Service (manages the merchant and customer onboarding workflow), the Reconciliation Service (orchestrates daily reconciliation runs across payment schemes), the Risk Scoring Service (coordinates risk assessment requests), and the Reporting Service (generates FCA returns, audit packs, and compliance summaries). Each service is independently deployable, stateless, and communicates with other services via well-defined internal APIs or asynchronous events via Kafka.

---

## Layer 4 — Domain Services Layer

The Domain Services Layer contains the core business and AI intelligence of the platform — the components that embody the platform's regulatory and commercial value. The PS25/12 Compliance Engine enforces all regulatory workflows mandated by the FCA regulation. The Safeguarding Breach Predictor applies AI forecasting models to predict liquidity shortfalls. The AML Detection Engine analyses transaction network patterns for money laundering signals. The KYC/KYB Engine extracts and validates identity data from documents using AI. The Merchant Business Model Risk Analyser applies a deterministic + AI-derived scoring framework to assess and monitor merchant risk. The Upsell & Churn Analytics Engine identifies revenue opportunities from existing customer transaction data. Each domain service is isolated — it owns its business rules and exposes them through a clean interface, with no direct database coupling to other services.

---

## Layer 5 — Data Layer

The Data Layer manages all persistence and data movement within the platform. PostgreSQL serves as the primary ACID-compliant relational database for all financial records, reconciliation entries, safeguarding account balances, and audit events — chosen for its proven reliability in regulated financial environments and its strong support for complex transactional integrity. Redis provides a high-speed cache layer for frequently accessed data such as merchant risk scores, exchange rates, and session tokens — reducing database load without sacrificing consistency. Apache Kafka provides the event streaming backbone, enabling asynchronous, decoupled communication between services and ensuring that every significant platform event (transaction ingested, reconciliation completed, breach predicted) is durably recorded and replayable. S3-compatible blob storage holds all document artefacts — uploaded identity documents, generated FCA audit packs, reconciliation evidence files, and policy documents.

---

## Layer 6 — Integration Layer

The Integration Layer manages all communication between the platform and external systems. Payment scheme adapters handle the ingestion and parsing of transaction data from Visa, Mastercard, Faster Payments, and SEPA — each scheme has its own data format and reconciliation logic, abstracted behind a common internal interface. The FCA Reporting Adapter formats and submits regulatory reports to the FCA's reporting infrastructure in the required schema. KYC/AML provider integrations connect to third-party identity verification and sanctions screening services used during onboarding. FX Rate Feed adapters pull real-time and historical exchange rate data used by the Safeguarding Breach Predictor. All external integrations are wrapped in circuit breakers — if an external service is unavailable, the platform degrades gracefully without cascading failures into compliance-critical workflows.

---

## Layer 7 — Security & Infrastructure Layer

The Security and Infrastructure Layer is the foundation upon which all other layers run. Kubernetes provides container orchestration — managing deployment, scaling, health checking, and self-healing of all platform services across availability zones. HashiCorp Vault manages all secrets, API keys, database credentials, and encryption keys — no secret is ever stored in application configuration or source code. The SIEM (Security Information & Event Management) system aggregates logs from all layers, providing real-time threat detection and alerting. The WAF filters all inbound web traffic. Terraform defines all infrastructure as code — every server, network rule, and Kubernetes configuration is version-controlled, reproducible, and auditable. This layer is invisible to end users but is the source of the platform's resilience, security, and operational consistency.

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
