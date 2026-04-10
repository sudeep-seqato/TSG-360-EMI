# TSG 360 EMI — Key Design Principles
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 1 of 10

---

## Overview

The TSG 360 EMI platform operates in a regulated financial environment where errors carry legal, financial, and reputational consequences. The following design principles govern every architectural and engineering decision made during the development of this platform — ensuring the system is not only technically robust but inherently compliant by design.

---

## Design Principles

**1. Security by Design**
Security is not a layer added at the end — it is embedded into every component from the first line of code. All data in transit is encrypted using TLS 1.3, all data at rest is encrypted using AES-256, and access to every resource is governed by role-based access control (RBAC). Threat modelling is conducted at the architecture stage, not as an afterthought.

**2. Regulatory Compliance as Architecture**
PS25/12 compliance requirements are treated as first-class architectural constraints, not features to be added later. Daily safeguarding reconciliations, FCA reporting workflows, and audit evidence generation are built directly into the data model and system workflows — ensuring the platform is compliant by default, not by configuration.

**3. Event-Driven, Audit-First**
Every significant action in the system — a transaction, a reconciliation run, a risk score change, a policy update — is recorded as an immutable event. This event log forms the foundation of the FCA audit trail, ensuring that every decision made by the platform can be traced, explained, and evidenced. Nothing is silently overwritten.

**4. Data Integrity & Accuracy**
Financial data demands absolute precision. The platform enforces strict data validation at every system boundary, uses ACID-compliant database transactions to prevent partial writes, and applies idempotency controls to ensure that duplicate events (e.g., from payment scheme retries) never corrupt financial records. Correctness is non-negotiable.

**5. Resilience & High Availability**
No single point of failure is permitted in the production architecture. The platform is designed for active-active redundancy across availability zones, with automatic failover, circuit breakers on all external integrations, and graceful degradation — so that a failure in one module does not cascade to others. EMI clients must be able to access their compliance data at all times.

**6. Modularity & Separation of Concerns**
Each module of the platform — onboarding, reconciliation, safeguarding, risk scoring — is designed as an independent, loosely coupled unit with well-defined interfaces. This means individual modules can be tested, deployed, updated, and scaled independently without affecting the rest of the system. It also means PS25/12 features can be prioritised and delivered first without blocking other modules.

**7. Scalability by Default**
The platform is designed to scale horizontally from day one — not retrofitted for scale later. Stateless services, event-driven processing, and database read/write separation ensure the system can grow from a handful of EMI clients to thousands without architectural changes. Transaction volumes, reconciliation loads, and concurrent users are all planned for at the infrastructure level from the start.

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
