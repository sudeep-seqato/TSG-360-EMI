# TSG 360 EMI — Data Flow Diagram
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Partner Proposal — Section 7 of 10

---

## Overview

The data flow diagram illustrates how data moves through the 360 EMI platform across two primary lifecycle flows. Both flows share the same five-layer swimlane structure, demonstrating how a single platform serves both real-time compliance operations and customer lifecycle management.

**Diagram file:** `diagrams/diagram3-data-flow.excalidraw`
*(Open at https://excalidraw.com or via the Excalidraw VS Code extension)*

---

## Swimlane Structure

| Lane | Actor | Role |
|---|---|---|
| 1 | Merchant / Customer | Initiates actions; receives decisions |
| 2 | External Providers | Payment schemes, KYC providers, FX feeds |
| 3 | 360 EMI Platform | Core processing — AI engines, compliance logic |
| 4 | Data Layer | Persistence — PostgreSQL, Kafka, blob storage |
| 5 | Compliance Team & FCA | Receives outputs — reports, alerts, audit packs |

---

## Flow 1 — Transaction Lifecycle

This flow covers the journey of a payment transaction from receipt to FCA compliance output.

**Step 1 — Payment Transaction Received (External Providers)**
A transaction arrives from an external payment scheme (Visa, Mastercard, Faster Payments, or SEPA). The data arrives in the scheme's native format — each scheme has a different structure, file format, and settlement timing.

**Step 2 — Scheme Adapter (360 EMI Platform)**
The Integration Layer's Scheme Adapter receives the raw transaction data, normalises it into the platform's internal format, validates it, and routes it to the appropriate processing pipeline. Any transaction that cannot be parsed or matched is flagged as "unidentified" and routed to the Unallocated Funds Handler.

**Step 3 — Event Published to Kafka (Data Layer)**
A normalised transaction event is published to the Kafka event stream. This decouples ingestion from processing — the transaction is durably recorded before any downstream processing begins. This guarantees no transaction is lost even if a downstream service is temporarily unavailable.

**Step 4 — Reconciliation AI Engine (360 EMI Platform)**
The Reconciliation AI Engine consumes the Kafka event, matches the transaction against the EMI's internal ledger, and posts the corresponding entry to the safeguarding account. Any unmatched transaction triggers a reconciliation exception workflow. The engine processes all transactions for the day and produces the daily reconciliation report by 06:00 UK time.

**Step 5 — Safeguarding Breach Predictor (360 EMI Platform)**
After reconciliation, the Safeguarding Breach Predictor analyses the updated safeguarding account balance against the predicted end-of-day position — factoring in pending settlements, FX movements, and historical patterns. If the predicted balance falls below the required regulatory threshold, an alert is raised immediately to the compliance team.

**Step 6 — FCA Report Generated & Filed (Compliance Team & FCA)**
The PS25/12 Compliance Engine compiles the daily reconciliation output, safeguarding position, and any breach alerts into the required FCA format. The Monthly FCA Safeguarding Return is generated on schedule and made available for compliance team review before submission. All outputs are stored as immutable audit evidence.

---

## Flow 2 — Merchant Onboarding Lifecycle

This flow covers the journey of a new merchant from application to an approved, monitored account.

**Step 1 — Merchant Applies (Merchant / Customer)**
A new merchant submits their onboarding application through the platform's self-service portal. They upload identity documents, business registration details, and their intended use case. The application triggers the automated onboarding pipeline.

**Step 2 — KYC / AML Provider (External Providers)**
The platform routes the merchant's identity data to a third-party KYC and AML screening provider for sanctions checks, PEP (Politically Exposed Person) screening, and document verification. Results are returned to the platform asynchronously.

**Step 3 — KYC/KYB Engine — AI Processing (360 EMI Platform)**
The KYC/KYB Engine receives both the merchant's submitted documents and the third-party verification results. The AI extracts and cross-validates data from documents, runs completeness checks, and flags any discrepancies for human review. A preliminary risk indicator is generated.

**Step 4 — Merchant Risk Analyser (360 EMI Platform)**
The Merchant Risk Analyser applies a deterministic regulatory scoring framework combined with AI-derived signals to produce a final risk score and assign the merchant to a risk band (Low / Medium / High). The risk band determines the monitoring frequency applied to the merchant's account going forward.

**Step 5 — Risk Score Stored in PostgreSQL (Data Layer)**
The risk score, risk band, assigned monitoring frequency, and full decision audit trail are persisted to the database. This record is immutable — any future changes to the risk score create a new audit entry rather than overwriting the original.

**Step 6 — Onboarding Approved / Referred (Merchant / Customer)**
Based on the risk score, the platform automatically approves low-risk merchants, refers medium-risk merchants for a brief manual review, or rejects high-risk applications. The merchant receives an automated notification with the outcome.

**Step 7 — Governance Hub Recorded (Compliance Team & FCA)**
The full onboarding decision — including all supporting evidence, KYC results, risk score, and approval rationale — is recorded in the Safeguarding Governance Hub. This creates the compliance record required for FCA audit purposes and ensures the acknowledgement letter workflow is triggered for approved merchants.

---

## Key Design Decisions Reflected in the Flows

| Decision | Rationale |
|---|---|
| Kafka as event backbone | Decouples ingestion from processing; guarantees no data loss during service restarts |
| Async third-party calls | KYC provider calls are non-blocking — platform continues processing while waiting |
| Immutable audit records | Every decision creates a new record, never overwrites — meets FCA audit requirements |
| Risk score → monitoring frequency | Automated risk-based monitoring removes manual compliance workload |
| All outputs to Governance Hub | Single source of truth for all compliance evidence — one place for FCA to audit |

---

*This document is part of SEQATO Software Solutions' Development Partner Proposal for TSG 360 EMI.*
*Submission Deadline: 30th March 2026, 9:00am CET*
