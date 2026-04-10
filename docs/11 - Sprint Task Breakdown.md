# TSG 360 EMI — Sprint Task Breakdown
**Prepared by:** SEQATO Software Solutions
**Document Type:** Development Sprint Plan — Section 11
**Development Period:** 7 April 2026 – 16 July 2026
**Total:** 267 Story Points · 14 Demos · 6 Parallel Streams

> **Authoritative source:** `TSG 360 EMI - Project Delivery Plan.xlsx` (Story Points + Delivery Plan sheets).
> The Dependency Matrix sheet notes are outdated and are NOT used in this document.

---

## FCA PS25/12 Deadline Status (7 May 2026)

All Priority 1 PS25/12 stories demo **before** the FCA hard deadline:

| Story | Demo Date | Days Before Deadline | Status |
|---|---|---|---|
| SAF-2 | 29 Apr | 8 days early | On track |
| REC-1 | 29 Apr | 8 days early | On track |
| SAF-1 | 30 Apr | 7 days early | On track |
| AUD-2 | 30 Apr | 7 days early | On track |
| AUD-1 | 4 May | 3 days early | On track |
| REC-2 | 5 May | 2 days early | On track |
| AI-1 | 6 May | 1 day early | On track (P2, not PS25/12 mandatory) |

**Governance stories post-deadline (not mandatory for PS25/12 go-live):**
- GOV-1: 27 May (Governance Hub — Silver tier, Priority 3)
- GOV-2: 27 May (Regulatory Change Scanner — Platinum tier)

---

## Team & Stream Assignment

| Stream | Developer(s) | Stories |
|---|---|---|
| A-1 | Java Dev 1 | SAF-1, AUD-1, AUD-5, AUD-3, PS25-4 |
| A-2 | Java Dev 2 | SAF-2, AUD-2, AUD-4 |
| B | Java Dev 3 | REC-1, GOV-1, REC-3 |
| C | Java Dev 4 | REC-2, GOV-2, GOV-3 |
| D | Python Dev 1 + 2 | AI-1, AI-2, AI-3 |
| E | React Dev + Node Dev | SAL-1, OB-1/2/3 |
| Infra | DevOps | Kubernetes, CI/CD, Kong, Vault |
| QA | QA Lead + QA Engineer | Int Test, UAT, NFT, VAPT |

---

## Sprint 0 — Foundation (7–14 Apr 2026)

Pure dev — no demo. All streams blocked on these 4 components.
Non-RBAC scaffolding builds Apr 10–14. RBAC-dependent code integrates from Apr 15.

| Story | Dev Dates | SP | Key Deliverables | Required By |
|---|---|---|---|---|
| S0-1: RBAC / Keycloak Identity Framework | 7–14 Apr | 3 | 6 roles: SUPER_ADMIN, COMPLIANCE_OFFICER (MFA), ONBOARDING_OFFICER, OPERATIONS, READ_ONLY, SYSTEM_SERVICE. JWT RS256: 15-min TTL users, 5-min TTL service accounts. Kong JWT validation + tier enforcement (403 TIER_UPGRADE_REQUIRED). 4-eyes approval: submitter ≠ approver enforced in use case layer. | All streams |
| S0-2: SHAP Attribution Library & Schema | 7–14 Apr | 3 | Shared SHAP waterfall React component. Feature importance serialisation schema stored in audit_log (7-year FCA retention). SHAPExplainerPort outbound port — all AI services call this port. | All AI stories |
| S0-3: Apache Camel Inbound Adapter Framework | 7–14 Apr | 3 | 4 adapter types: SFTP Batch (poll 60min, SHA-256 hash lock), REST/Webhook (sync ACK, Idempotency-Key), JDBC Legacy (delta query on last_modified), MQ (ActiveMQ/IBM MQ). Normalise all formats → batch.received Kafka topic. | REC-1, REC-2, SAF-2 |
| S0-4: Hexagonal Domain Skeleton + PostgreSQL Schema Bootstrap | 7–14 Apr | 3 | 6 aggregate roots: SafeguardingAccount, ReconciliationRun, OnboardingApplication, Wallet, MerchantProfile, ComplianceCase. Value objects: Money (BigDecimal, ISO 4217), RiskScore (0–100), CoverageRatio. Flyway V1 migration. Immutable audit_log (write-once, trigger + RLS enforced — FCA requirement). | All stories |

**Sprint 0 Definition of Done:** Every developer can clone, build, and deploy to dev environment. CI pipeline green. All 4 Camel adapter types route to Kafka. audit_log rejects UPDATE/DELETE.

---

## Priority 1 — PS25/12 Compliance Bundle

### Demo 1 — Wednesday 29 April 2026
BA: 7–9 Apr | TSG Sign-off: 9 Apr | Dev: 10–21 Apr | Int Test: 22–23 Apr | UAT: 24–28 Apr

| Story | Tier / Service | Use Cases | Kafka IN / OUT | Key Tasks |
|---|---|---|---|---|
| SAF-2: Safeguarding Reconciliation Engine (Internal + External) | SILVER reconciliation-svc | ProcessBatchUseCase, MatchTransactionUseCase, ProduceReconciliationReportUseCase | IN: batch.received · OUT: reconciliation.completed | Internal recon (EMI ledger vs safeguarding account); External recon (bank statement vs EMI ledger); SHA-256 batch idempotency lock; run state machine OPEN→RUNNING→CLOSED→EXCEPTION; same-day shortfall/excess detection; approval workflow for excess release; Outbox pattern publisher |
| REC-1: Scheme Reconciliation — BACS & Faster Payments | SILVER reconciliation-svc | ProcessBatchUseCase, MatchTransactionUseCase | IN: batch.received · OUT: reconciliation.completed | BACS + Faster Payments Camel parsers plug into S0-3 framework; auto-match ≥99.5% confidence; WALLET_IN/OUT/TO_WALLET transaction type detection; unmatched item queue; FX variance tolerance |

---

### Demo 2 — Thursday 30 April 2026
SAF-1: BA 7–9 Apr | Dev 10–22 Apr | Int Test 23–24 Apr | UAT 27–29 Apr
AUD-2: BA 14–16 Apr | Dev 17–22 Apr | Int Test 23–24 Apr | UAT 27–29 Apr
SAL-1: BA 7–9 Apr | Dev 10–22 Apr | Int Test 23–24 Apr | UAT 27–29 Apr

| Story | Tier / Service | Use Cases | Kafka IN / OUT | Key Tasks |
|---|---|---|---|---|
| SAF-1: Safeguarding Balance Monitor + Breach Predictor | SILVER safeguarding-svc | CalculateCoverageUseCase, PredictBreachUseCase | OUT: safeguarding.breach.predicted, safeguarding.shortfall.detected | ARIMA + Monte Carlo 24h coverage forecast (Python sidecar localhost:8001); SHAP breakdown per forecast hour; Redis ForecastCachePort; thresholds: Safe ≥105%, Early Warning ≤103%, Hard Breach <100%; FX-denominated safeguarding via prior business day spot rate; WebSocket breach alert |
| AUD-2: Resolution Pack Generator (Config / Data Upload) | SILVER audit-svc | ResolutionPackPort (inbound) | — | No real-time data dependency. Jinja2 PDF templates; trust account holders + insurance data UI; bundle audit log + reconciliation runs + coverage history → downloadable ZIP |
| SAL-1: Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics Dashboard | PLATINUM sales-engine | UpsellRecommendationUseCase, LaunchCampaignUseCase | IN: churn.signal.detected, case.escalated | Phase 1a (no AI-3 dependency): Revenue Opportunities UI; Campaign Launch workflow; Sales Analytics Dashboard; collaborative filtering recommendation engine (cold-start: synthetic data) |

---

### Demo 3 — Monday 5 May 2026
AUD-1: BA 14–16 Apr | Dev 17–24 Apr | Int Test 27–28 Apr | UAT 29 Apr–1 May | Demo 4 May
REC-2: BA 7–9 Apr | Dev 10–27 Apr | Int Test 28–29 Apr | UAT 30 Apr–4 May | Demo 5 May

| Story | Tier / Service | Use Cases | Kafka IN / OUT | Key Tasks |
|---|---|---|---|---|
| AUD-1: Safeguarding Summary + FCA Auto-fill | SILVER audit-svc | AuditLogQueryPort, FcaReturnPort (inbound) | IN: safeguarding.breach.predicted, reconciliation.completed | FCA Annex R return auto-fill from ReconciliationRun + SafeguardingAccount data; annual safeguarding audit pack PDF; INSERT-ONLY audit_log with SHA-256 hash chain (trigger + RLS enforced); 7-year retention via PostgreSQL row security |
| REC-2: Scheme Reconciliation — CHAPS, SEPA & Card Schemes | SILVER reconciliation-svc | Same ProcessBatchUseCase as REC-1 with new parsers | IN: batch.received · OUT: reconciliation.completed | CHAPS, SEPA, Visa, Mastercard Camel parsers plug into same S0-3 framework; 8-day reconciliation window support; scheme mismatch exception escalation; agent/distributor handling |

---

### Demo 4 — Wednesday 6 May 2026
BA: 7–9 Apr | Dev: 10–28 Apr | Int Test: 29–30 Apr | UAT: 1–5 May

| Story | Tier / Service | Use Cases | Kafka IN / OUT | Key Tasks |
|---|---|---|---|---|
| AI-1: Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate Workflow | GOLD wallet-detective | ClusterWalletsUseCase, FreezeWalletUseCase, ScoreWalletRiskUseCase | IN: batch.received · OUT: wallet.cluster.detected | Louvain graph clustering (Python NetworkX); pattern detection (circular flow, micro-splitting, high velocity); SHAP-attributed fraud indicators per cluster; Inspect / Freeze (COMPLIANCE_OFFICER) / Escalate (→ auto-create ComplianceCase in GOV-3) actions; activity timeline; interactive graph visualisation API |

---

**PS25/12 PRODUCTION GO-LIVE: Thursday 7 May 2026**
Blue-Green deployment for all PS25/12 pods. 60-second auto-rollback if health checks fail.
Kong traffic switch Blue → Green. Smoke tests in production. TSG UAT sign-off obtained 5–6 May.

---

## Remaining Stories — Post Go-Live (8 May – 16 Jul 2026)

### Demo 5 — Friday 22 May 2026
BA: 5–7 May | Dev: 8–14 May | Int Test: 15–18 May | UAT: 19–21 May

| Story | Tier / Service | Use Cases | Kafka IN | Key Tasks |
|---|---|---|---|---|
| AUD-5: Breach and Incident Reports | SILVER audit-svc | GenerateBreachReportUseCase, GenerateIncidentReportUseCase | safeguarding.breach.predicted, case.escalated | Auto-generate breach/incident reports; PDF export; email trigger to COMPLIANCE_OFFICER; incident timeline view; SIEM publisher port |

---

### Demo 6 — Wednesday 27 May 2026
GOV-1: BA 30 Apr–4 May | Dev 5–19 May | Int Test 20–21 May | UAT 22–26 May
GOV-2: BA 6–8 May | Dev 11–19 May | Int Test 20–21 May | UAT 22–26 May

| Story | Tier / Service | Use Cases | Kafka IN | Key Tasks |
|---|---|---|---|---|
| GOV-1: Governance Hub — All 4 Tabs (PS25/12 Governance Controls) | SILVER governance-svc | GovernanceHubPort (inbound) | fx.rate.updated | Tab 1: Insurance & Guarantee Arrangements (Type A/B/C FCA rules engine, expiry alerts); Tab 2: Acknowledgement Letters (Jinja2 PDF templates); Tab 3: Policies & Procedures Repository (MinIO storage, approval workflow, version diff viewer); Tab 4: Third-Party Due Diligence (agreements, 30-day expiry alert) |
| GOV-2: Regulatory Change Scanner | PLATINUM governance-svc | RegulatoryChangePort (inbound, scheduler-triggered) | — | NLP-powered FCA/PRA publication scanning; regulatory diff detection; alert COMPLIANCE_OFFICER on new obligations; RegulatoryFeedPort (FCA RSS/API); GovernancePolicyRepositoryPort |

---

### Demo 7 — Tuesday 2 June 2026
BA: 7–11 May | Dev: 12–25 May | Int Test: 26–27 May | UAT: 28 May–1 Jun

| Story | Tier / Service | Use Cases | Kafka IN / OUT | Key Tasks |
|---|---|---|---|---|
| AI-2: Merchant Risk Analyser (Full Module) | GOLD merchant-risk | ScoreMerchantDNAUseCase, FlagHighRiskMerchantUseCase | IN: batch.received · OUT: merchant.risk.scored | MerchantProfile aggregate; deterministic scoring (9 rule factors); NLP + Random Forest DNA scoring; risk band = max(deterministic, DNA); SHAP on every score; automated monitoring frequency adjustment. SCHEMA LOCK REQUIRED by end of Int Test (27 May) — GOV-3 and OB suite depend on this |

---

### Demo 8 — Thursday 4 June 2026
BA: 15–19 May | Dev: 20–27 May | Int Test: 28–29 May | UAT: 1–3 Jun

| Story | Tier / Service | Use Cases | Kafka IN | Key Tasks |
|---|---|---|---|---|
| AUD-4: Merchant Risk Analysis Report | PLATINUM audit-svc | MerchantRiskReportUseCase | merchant.risk.scored | Auto-generate merchant risk report; PDF with SHAP breakdown; risk trend charts; AuditLogRepositoryPort (INSERT-ONLY) |

---

### Demo 9 — Friday 19 June 2026
BA: 28 May–1 Jun | Dev: 2–11 Jun | Int Test: 12–15 Jun | UAT: 16–18 Jun

| Story | Tier / Service | Architecture | Key Tasks |
|---|---|---|---|
| REC-3: Intelligence Hub Dashboard + RBAC Management UI | SILVER intelligence-hub | Read-model aggregation via Redis (<10ms) — no direct DB queries | KPI tiles: Transactions, Active Wallets, Settlement Queue, Safeguarding Health (SAF-1/2), Threat Level (AI-1); Reconciliation Pulse (REC-1/2 match rates); Smart Action Feed; Governance Snapshot (GOV-1); RBAC Management UI |

---

### Demo 10 — Monday 22 June 2026
BA: 1–3 Jun | Dev: 4–12 Jun | Int Test: 15–16 Jun | UAT: 17–19 Jun

| Story | Tier / Service | Use Cases | Kafka IN | Key Tasks |
|---|---|---|---|---|
| AUD-3: Reconciliation Summary + Transaction Monitoring Report | SILVER audit-svc | ReconciliationReportUseCase, TransactionMonitoringReportUseCase | reconciliation.completed | Scheduled weekly report; flagged transaction drill-down; unmatched queue review; PDF/Excel export |

---

### Demo 11 — Tuesday 23 June 2026
BA: 1–5 May | Dev: 6 May–15 Jun | Int Test: 16–17 Jun | UAT: 18–22 Jun
Single combined release — OB-1, OB-2, OB-3 cannot be deployed separately.

| Story | Tier / Service | Use Cases | Kafka OUT | Key Tasks |
|---|---|---|---|---|
| OB-1/OB-2/OB-3: Onboarding Full Suite (Single Release) | GOLD onboarding-svc + kyc-adapter + aml-adapter | SubmitApplicationUseCase, RunKYCCheckUseCase | onboarding.completed | OB-1: 8-step wizard + OTP + AI document extraction (OCR) + liveness/identity verification. OB-2: 13 automated KYC/KYB checks; Risk-Adaptive KYC/KYB engine; UBO ownership mapping (graph); OnboardingApplication aggregate; 4-eyes approval (A/B/C decision is terminal). OB-3: Analyst dashboard; onboarding status pipeline; compliance officer decision UI. Integrates AI-2 merchant scoring (schema lock by 27 May required) |

---

### Demo 12 — Tuesday 30 June 2026
BA: 3–5 Jun | Dev: 8–22 Jun | Int Test: 23–24 Jun | UAT: 25–29 Jun

| Story | Tier / Service | Use Cases | Kafka IN | Key Tasks |
|---|---|---|---|---|
| AI-3: EMI Sales — Customer Portfolio + Churn Predictor + SHAP Layer | PLATINUM churn-predictor + sales-engine | ChurnPredictionUseCase, UpsellRecommendationUseCase | case.escalated | XGBoost churn model (MLflow: staging→shadow→production); SHAP layer; incorporates AI-2 merchant risk scores as input feature; customer portfolio view; customer 360 view; cold-start on synthetic data; churn.signal.detected Kafka event |

---

### Demo 13 — Wednesday 1 July 2026
BA: 4–8 Jun | Dev: 9–23 Jun | Int Test: 24–25 Jun | UAT: 26–30 Jun

| Story | Tier / Service | Use Cases | Kafka IN | Key Tasks |
|---|---|---|---|---|
| GOV-3: Compliance Co-Pilot — SAR Generator + AML Case Workflow | PLATINUM compliance-copilot | EscalateCaseUseCase, GenerateSARUseCase, RunPolicyNLPUseCase | merchant.risk.scored, wallet.cluster.detected | ComplianceCase aggregate (SAR only COMPLIANCE_OFFICER; once submitted, immutable); Jinja2 template SAR generator (no external LLM — data sovereignty: GDPR Art 28 + POCA 2002 + FCA PS25/12); AML case workflow (open→investigate→escalate→close/SAR); receives ComplianceCase from AI-1 Escalate action; risk profile feedback → triggers AI-2 monitoring schedule + AI-3 model update |

---

### Demo 14 (FINAL) — Thursday 16 July 2026
PS25-4: BA 23–25 Jun | Dev 26 Jun–8 Jul | Int Test 9–10 Jul | UAT 13–15 Jul

| Story | Tier / Service | Use Cases | Key Tasks |
|---|---|---|---|
| PS25-4: Scenario Lab / Forecast Simulator + Threshold Settings | PLATINUM safeguarding-svc + governance-svc | SafeguardingForecastPort (what-if simulation) | Interactive ARIMA forecast simulator; multi-scenario comparison; configurable thresholds stored in governance.policies_procedures; real-time threshold impact preview; uses SAF-1 safeguarding balance schema |
| SAL-1 Phase 1b: AI Retention Actions | PLATINUM sales-engine | — | Churn predictor integration (AI-3); AI Retention Actions; SHAP layer on retention recommendations — integrates after AI-3 demo 30 Jun |

---

## Key Dependencies

| Dependency | Lock Date | Risk Level |
|---|---|---|
| AI-2 schema lock → OB suite + GOV-3 | 27 May (end of Int Test) | RISK — GOV-3 stubs merchant risk panel day 1; integrates post 2 Jun |
| AI-1 Escalate → GOV-3 auto-create ComplianceCase | API contract by 14 Apr (Sprint 0 end) | OK — 17 working day buffer |
| AI-2 scores → AI-3 customer health model | AI-3 dev starts 8 Jun; AI-2 demo 2 Jun; 3-day buffer | OK |
| GOV-3 case-close → AI-2 + AI-3 risk profile update | Event schema agreed by 14 Apr (Sprint 0) | RISK — must be agreed before any AI dev starts |
| REC-3 reads SAF-1/2 + REC-1/2 + GOV-1 + AI-1 | All upstream demo by 27 May; REC-3 dev starts 2 Jun | OK — 2–19 working day buffers |

---

## VAPT & NFT Schedule

| Activity | Start | Scope |
|---|---|---|
| NFT (Non-Functional Testing) | Rolling — per story Int Test phase | Performance evidence required before each demo |
| VAPT Pass 1 | 15 June 2026 | Kong/Keycloak/API layer — vulnerability assessment + penetration testing |

---

## Master Demo Calendar

| # | Demo Date | Stories | Story Points |
|---|---|---|---|
| Demo 1 | 29 Apr 2026 | SAF-2, REC-1 | 16 |
| Demo 2 | 30 Apr 2026 | SAF-1, AUD-2, SAL-1 | 29 |
| Demo 3 | 4–5 May 2026 | AUD-1 (4 May), REC-2 (5 May) | 29 |
| Demo 4 | 6 May 2026 | AI-1 | 21 |
| PS25/12 GO-LIVE | 7 May 2026 | All PS25/12 pods | — |
| Demo 5 | 22 May 2026 | AUD-5 | 5 |
| Demo 6 | 27 May 2026 | GOV-1, GOV-2 | 29 |
| Demo 7 | 2 Jun 2026 | AI-2 | 13 |
| Demo 8 | 4 Jun 2026 | AUD-4 | 8 |
| Demo 9 | 19 Jun 2026 | REC-3 | 8 |
| Demo 10 | 22 Jun 2026 | AUD-3 | 8 |
| Demo 11 | 23 Jun 2026 | OB-1/2/3 | 34 |
| Demo 12 | 30 Jun 2026 | AI-3 | 21 |
| Demo 13 | 1 Jul 2026 | GOV-3 | 21 |
| Demo 14 (FINAL) | 16 Jul 2026 | PS25-4, SAL-1 Ph1b | 13 |

**Total: 267 Story Points · 14 Demos · 6 Parallel Streams · 7 Apr → 16 Jul 2026**
