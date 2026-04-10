# TSG 360 EMI — Complete Feature Specification
**Sources:** Live prototype walkthrough (Chrome analysis, 5 Apr 2026) + Meeting recordings (2 Apr 2026, two sessions)
**Prepared by:** SEQATO Software Solutions
**Status:** Internal reference document for proposal and development planning

---

## 1. Platform Overview

**360 EMI** is a unified SaaS intelligence and operations platform for Electronic Money Institutions (EMIs) under FCA regulation. It provides end-to-end lifecycle management across compliance, operations, risk, onboarding, and commercial intelligence.

### Primary Regulatory Drivers
- **FCA PS25/12** — Enhanced safeguarding requirements for payment firms (effective 7 May 2026). Mandates daily safeguarding reconciliation, monthly FCA returns, annual audit packs, governance controls over insurance and acknowledgement letters.
- **MLR 2017** — Money Laundering Regulations, AML/CTF compliance framework.
- **FCA FG24/1** — AML/CTF guidance for payment institutions.

### Target Users

| User Role | Primary Module | Key Responsibility |
|---|---|---|
| Compliance Officer | EMI Intel, Governance Hub | FCA reporting, AML cases, audit evidence, governance oversight; SAR escalation |
| Operations / Finance | Safeguarding, Reconciliation | Daily reconciliation runs, safeguarding fund management |
| Risk Analyst | Wallet Detective, Merchant Risk | Fraud detection, merchant monitoring, AML triage |
| Onboarding Analyst | EMI Onboarding | KYC/KYB application review, compliance checks, decision routing |
| Manager | Approval Workflows | Approval of Freeze/Escalate actions, threshold changes, high-risk decisions |
| 2nd Line Reviewer | Compliance Co-pilot, Audit | Independent validation of AML cases and audit evidence packs |
| Account Manager / Sales | EMI Sales | Customer health, churn prevention, upsell campaigns |
| Board / Executive | Intelligence Hub, Audit Generator | Board reporting, audit readiness, platform-level KPIs |

### Three Module Pillars

| Module | Complexity | Revenue Contribution (per client/month) |
|---|---|---|
| **EMI Intel** | High — PS25/12 compliance core + AI risk engines | PS25/12 features only: ~£1,500; Full Intel: ~£4,000 |
| **EMI Onboarding** | Medium — KYC/KYB + AI document processing | Intel + Onboarding: ~£8,000 |
| **EMI Sales** | Medium — AI churn/upsell (requires AI logic) | Full platform: higher (not yet disclosed) |

### Delivery Priority (updated after Plan Review Meeting — 6 Apr 2026)

| Priority | Feature Bundle | Target | Rationale |
|---|---|---|---|
| **1 — April (absolute must)** | SAF-1, SAF-2, REC-1, REC-2, AUD-1, AUD-2 | April demo | FCA PS25/12 compliance evidence bundle. SAF-1 + SAF-2 demo together (30 Apr). REC-1 + REC-2 alongside. AUD-1 + AUD-2 complete the FCA return and resolution pack. |
| **2 — Next** | AI-3 (Churn Predictor), SAL-1 (Upsell Engine) | Brought forward | Primary USP for clients who already have compliance tools. Differentiator for commercial penetration. |
| **3** | Governance Hub (GOV-1, GOV-2, GOV-3) | After Priority 2 | Important but not the immediate driver for the global compliance partner go-to-market. |
| **4 — Last** | Onboarding (OB-1, OB-2, OB-3) | Last | Onboarding market is crowded with long sales cycles. Sales strategy: enter via safeguarding/reconciliation, upsell onboarding 3–4 months post go-live. |

**Context:** TSG has agreed a global compliance partnership with a firm taking 360 EMI to 200+ clients across UK, Canada, and UAE. This partner enters clients primarily via safeguarding and reconciliation — not onboarding. REC-1 and REC-2 are therefore part of the Priority 1 bundle: *"When a client buys safeguarding they will also buy reconciliation — it comes part of the measurement."* (Bala, Plan Review Meeting)

### Commercial Tiers

The platform is deployed as a **per-client, tier-based deployment**. Each client receives a complete isolated stack (no multi-tenancy). The commercial tier controls which modules are deployed via `values.yaml` in the Helm chart.

| Tier | Annual Price | Stories Included | Deployment |
|---|---|---|---|
| **Silver** | £81,000 | S0-1/2/3/4 + SAF-1, SAF-2, REC-1, REC-2, REC-3, AUD-1, AUD-2, AUD-3, AUD-5, GOV-1 | Always deployed — base stack |
| **Gold** | £162,000 | All Silver + AI-1, AI-2, OB-1, OB-2, OB-3 | Added via `helm upgrade` (~5 min, zero downtime) |
| **Platinum** | £324,000 | All Gold + AUD-4, GOV-2, GOV-3, AI-3, SAL-1, PS25-4 | Added via `helm upgrade` |

**Notes:**
- OB-1, OB-2, OB-3 are deployed as a **single unit** in Gold — they cannot be released individually
- Tier upgrade: change `tier:` in `values.yaml` → ArgoCD detects Git change → new pods deploy → Flyway activates new DB schemas → Kong API routes go live
- Sprint 0 foundation (S0-1 to S0-4) is always deployed regardless of tier

### Target Market
- Primary: 200+ UK EMIs
- Next phase: GCC EMIs (post-PS25/12 go-live date)

---

## 2. Module 1 — EMI Intel

### 2.1 Intelligence Hub
**URL:** `/intel`
**Purpose:** Master operational dashboard — single screen to understand the entire EMI's risk posture in real-time. Aggregates signals from all 10 sub-modules so the user knows where to focus without checking each one individually.

#### Live KPI Tiles
| KPI | Prototype Value | Source |
|---|---|---|
| Transactions Today | 142,847 (+12.3%) | Scheme reconciliation engine |
| Active Wallets | 89,234 | Wallet registry |
| Settlement Queue | £4.2M | Reconciliation pending items |
| Safeguarding Health | 104.2% | Safeguarding Breach Predictor |
| Threat Level | 34/100 (Moderate) | Composite of all risk modules |

#### Dashboard Panels
- **Safeguarding Health gauge** — real-time coverage ratio vs. 100% minimum. Pulls from Safeguarding Breach Predictor. Tooltip explains: time-series simulation methodology, data sources, potential shortfall window.
- **Reconciliation Pulse** — auto-match status per payment scheme (Visa, Mastercard, Faster Payments, SEPA). Green at ≥99.5% threshold; amber at 98–99.5%; red below 98%. Thresholds configurable.
- **Smart Action Feed** — prioritised cross-module alerts (High / Medium priority). Each action has a "Take Action" button that navigates directly to the relevant module. This is the primary daily workflow entry point for compliance officers.
- **Governance Snapshot (PS25/12)** — five governance scores: Health, Document Coverage, Expiry Risk, Third-Party Risk, Policy Compliance. Pulled directly from Governance Hub.
- **Board-Level Reporting** — status indicators pulling from Safeguarding, depending on selected reporting period.

#### Key Design Principle
Every card has an expandable tooltip explaining the AI model and methodology, the data sources used, and any formulas applied. This **Explainable AI principle** is applied consistently throughout the entire platform — every AI score is accompanied by SHAP (SHapley Additive exPlanations) attribution.

---

### 2.2 Safeguarding Module (PS25/12 Core)
**Story IDs:** SAF-1 (Breach Predictor), SAF-2 (Reconciliation Control)
**URL:** `/safeguarding`
**Purpose:** The primary PS25/12 compliance module. PS25/12 requires both internal and external reconciliation to be performed at least once on each reconciliation date. The system auto-detects valid reconciliation dates (excludes weekends, UK bank holidays, relevant foreign market closures).

**Overall coverage display:** Real-time coverage ratio (e.g. 104.1%) vs. required minimum (100%). Breach probability for next 24h window (e.g. 12.4%).

> **Development note (from Plan Review Meeting):** SAF-1 and SAF-2 are **functionally coupled** — SAF-1 alone cannot confirm safeguarding compliance because the balance has not yet been reconciled. Both must demo on the same date (**30 April**), developed in parallel from 10 April. One Java developer takes SAF-1, a second takes SAF-2 simultaneously.

---

#### 2.2a Safeguarding Breach Predictor — SAF-1 (Forward-Looking)
**Purpose:** Predicts whether safeguarding funds will fall below the regulatory threshold within the next 24 hours.

**Forecasting Models:**
- **ARIMA** (AutoRegressive Integrated Moving Average) — time-series model for hour-by-hour coverage forecasting
- **Monte Carlo simulation** — probabilistic scenario modelling (used in Scenario Lab / Forecast Simulator)

**24-Hour Coverage Forecast:**
- Hour-by-hour prediction with confidence intervals displayed as a band chart
- Interactive — click any point on the forecast line to see the SHAP attribution for that specific hour
- SHAP factors (example): Settlement Inflows +30%, FX Volatility -10%, Payout Volume -5%
- Forecast summary in plain English: e.g. "Large payouts expected before settlements arrive — liquidity gap predicted at T+6h"
- Confidence score per hour
- Distance to threshold shown as a margin

**Breach probability per client card:**
- Each EMI client shown as a card with breach probability
- Clicking opens full detail: model methodology, data sources, top contributing features with % attribution

**Configurable Thresholds (via Threshold Settings module):**
| Threshold | Default Value | Meaning |
|---|---|---|
| Safe | ≥ 105% | No action required |
| Early Warning | ≤ 103% | Alert raised, monitor closely |
| Hard Breach | < 100% | Safeguarding funds fall below client liability |

**Data Sources:**
- Client funds: e-money wallets, payment accounts, pending merchant settlements
- Safeguarding balance: open banking APIs pulling balances from reserve accounts and trust accounts with partner banks

**Scenario Lab:** Lets users model "what if" scenarios — e.g. what happens to coverage if £250K is transferred in vs. £500K.

---

#### 2.2b Reconciliation Control — SAF-2 (Retrospective)
**Purpose:** Ensures that safeguarding amount calculations are correct by matching ledger entries to external data. PS25/12 requires two types of reconciliation to be performed at least once on each reconciliation date.

**What Daily Reconciliation Means in Practice (PS25/12):**
1. **Internal Reconciliation** — Compare all customer balances, unallocated funds, and expected safeguarded totals (the _safeguarding requirement_) against the funds and assets already segregated (the _safeguarding resource_). Purpose: ensure internal systems accurately reflect what should be safeguarded.
2. **External Reconciliation** — Match what the firm's internal system says is in safeguarding accounts against what the bank or custodian confirms. Purpose: detect timing errors, missing deposits, bank-side errors, or misallocated funds.
3. **Identify and act on any shortfall or excess — same day:**
   - **Shortfall** (e.g. customer funds = £10,000,000 but safeguarding account holds £9,985,000 → £15,000 shortfall): the firm must top up the safeguarding account **on the same day**, using its own funds if necessary. A reverse entry is made when the delayed settlement arrives.
   - **Excess** (e.g. safeguarding account holds more than required): the excess **must be withdrawn same day** — holding excess without basis is also a breach.

**Internal Reconciliation** (Ledger → Customer Funds):
- Matches: EMI's internal accounting ledger vs. what customers hold in their e-wallets
- Shows: ledger source, required customer funds (safeguarding requirement), safeguarding resource, variance, last reconciliation date, next reconciliation date
- The system knows the IBAN of every EMI customer (all UK EMI customers have an IBAN)

**External Reconciliation** (Bank Data → Safeguarding Amount):
- Matches: bank account balance (from open banking API) vs. safeguarding account records in the internal system
- Shows: safeguarded amount per bank, variance, matching status
- PS25/12 specifically also requires tracking of unallocated/unidentified funds

**Same-Day Remediation Workflow:**
- If reconciliation detects a shortfall, the system immediately raises a **CRITICAL** alert with a specific top-up instruction: amount, receiving safeguarding account, and recommended source of funds
- Compliance officer approves and initiates the top-up transfer via the platform's action panel
- When the delayed settlement arrives, the system auto-detects and processes the reversal
- All steps — shortfall detected, top-up initiated, settlement arrived, reversal processed — are recorded in the immutable audit log with timestamps

**Excess Funds Removal Workflow:**
- If external reconciliation shows the safeguarding account holds more than the calculated safeguarding requirement, an **EXCESS** alert is raised
- System calculates the exact amount to withdraw and prompts compliance officer to initiate removal
- Removal is logged with justification; audit trail confirms the safeguarding account is restored to the correct level

**Reconciliation Log (Live / Immutable):**
- Real-time event log: event type (e.g. "variance detected", "shortfall top-up initiated", "excess removal", "reversal processed", "adjustment correction"), trigger source, status, aging
- Each entry has tooltip: regulatory context, data sources, event type
- Write-once — constitutes the live FCA audit evidence trail
- Aging SLA columns: T+1 / T+3 / T+5 (example: £2.3M in unallocated funds across aging buckets)

**Unallocated / Unidentified Funds Tab:**
- Surfaced separately from main log (PS25/12 specifically requires this tracking)
- **PS25/12 rule:** funds received without a matching customer reference must be classified as "unidentified relevant funds" until they can be matched to a specific customer or returned. They must be included in the daily safeguarding calculation until resolved.
- Shows: timing, aging, trigger source, statuses, expected resolution date
- Has its own explainable AI section for pattern-based matching suggestions

**Agent / Distributor Funds:**
- PS25/12 requires that if an agent or distributor holds customer funds on behalf of the EMI (e.g. a distributor collects e-money top-ups), those funds must be:
  - Reflected in the **internal reconciliation** as part of the safeguarding requirement
  - Checked against the agent's own account balance in the **external reconciliation**
- The platform tracks agent accounts separately and includes them in the daily reconciliation run

**FX-Denominated Safeguarding:**
- If customers hold balances in foreign currencies (e.g. €1,000,000) but the safeguarding account is held in GBP, the platform must:
  - Convert daily using the **prior business day's spot rate** (not live intraday rate, per PS25/12 guidance)
  - Ensure the GBP safeguarding account holds at least the sterling equivalent of the EUR (or other currency) customer balances
- The system automatically fetches the prior day closing rate from the FX Rate Feed each morning, applies it to all non-GBP customer balances, and includes the converted requirement in the daily internal reconciliation
- Any FX movement that causes the GBP equivalent to fall below the required level triggers an automatic shortfall alert even if no transactions have been processed

---

#### 2.2c Safeguarding Alerts & Actions
**Purpose:** Summary of all risk alerts from both forward-looking (Breach Predictor) and retrospective (Reconciliation Control) sections.

**Alert format (example — SA-001 to SA-005):**
- Risk alert description
- AI model methodology used
- SHAP feature attributions (which factors drove this alert)
- Confidence level
- Operational impact description
- Reference number for traceability
- AI recommended action (specific, actionable)

**Example alert + recommendation:**
> Alert: "Large Visa settlement pending — safeguarding gap risk"
> Action: "Contact Visa operations to verify batch status. If delay confirmed beyond T+4 hours, initiate contingency funding of £1.2M from reserve account."

---

### 2.3 Scheme Reconciliation (Multi-Scheme)
**Story IDs:** REC-1 (BACS + Faster Payments), REC-2 (CHAPS, SEPA, Card Schemes)
**URL:** `/reconciliation`
**Purpose:** Automated reconciliation of transaction data from external payment schemes against the EMI's internal ledger. Identifies mismatches for manual review or investigation.

> **Priority note:** REC-1 and REC-2 are part of the Priority 1 April bundle (alongside SAF-1, SAF-2, AUD-1, AUD-2). When a client purchases safeguarding, they also purchase reconciliation — it forms part of the compliance measurement bundle for the global compliance partner's go-to-market.

**Transaction Types (internal ledger):**
| Type | Description | Reconciled Externally? |
|---|---|---|
| WALLET_IN | Inbound funds to a customer e-wallet from an external scheme (e.g. Faster Payments, Visa credit) | Yes — matched against scheme batch files |
| WALLET_OUT | Outbound payment from a customer e-wallet to an external recipient | Yes — matched against scheme batch files |
| WALLET_TO_WALLET | Internal transfer between two e-wallets within the same EMI | **No** — internal ledger entry only; no external scheme file exists |

**WALLET_TO_WALLET clarification:** These transactions exist only in the EMI's own ledger. There is no corresponding scheme batch file. They are included in the internal safeguarding reconciliation (customer funds total) but are excluded from scheme reconciliation matching.

**Schemes supported in prototype:** Visa, Mastercard, Faster Payments, SEPA (more can be added)

**Prototype Stats:**
| Metric | Value |
|---|---|
| Total Processed | 65,263 transactions |
| Auto-Matched | 65,063 (99.7%) |
| Manual Review Queue | 135 |
| Unmatched | 70 |
| FX Variance | $0.031 (within tolerance) |

**Matching Logic:**
- Uses: transaction history matching, date matching, merchant correlation
- Confidence score per transaction (e.g. 98.5%)
- Auto-matches at ≥ 99.5% threshold (configurable); below threshold → manual review queue

**Transaction Explorer:**
- Filterable/searchable table with: scheme, reference, amount, currency, date, confidence score, status
- Status workflow: matched → pending → unmatched → investigate
- Per-row actions: Investigate / Review

**Integration model (confirmed in meeting):**
- Schemes send **batch files** (not real-time APIs) — each scheme has its own data format
- Platform ingests and normalises batch files
- Each scheme integration is **charged separately** from the licence fee
- Some clients have existing reconciliation systems and just need a data feed published; others need full integration built from scratch

**Actions:** Auto-Reconcile All, Filter, Search, Export

---

### 2.4 Wallet Detective (Financial Crime Analytics)
**URL:** `/wallet-detective`
**Purpose:** Detects hidden financial crime and fraud patterns within the EMI's wallet ecosystem. Unlike traditional fraud detection (which analyses single wallets in isolation), this analyses patterns across the entire connected wallet network.

**Graph Visualisation:**
- Interactive hub-and-node transaction network (7+ wallet nodes with transaction weights shown)
- Each node = a wallet; edge weight = transaction frequency/volume
- Clicking any node shows: connections, recent transactions, risk attribution breakdown

**Suspicious Cluster Detection (AI/ML):**
Three active clusters in prototype:
| Cluster | Risk Score | Pattern Type |
|---|---|---|
| CL-4821 | 92% | Circular Flow |
| CL-3917 | 78% | Micro-Splitting |
| CL-2204 | 65% | High Velocity |

**Fraud Pattern Indicators (SHAP-attributed):**
| Indicator | Description |
|---|---|
| Circular Flow | Money moving in a circular pattern between wallets — layering indicator |
| Amount Variance | High variance in transaction amounts — structuring indicator |
| Round Numbers | Unusual frequency of round-number transactions — structuring indicator |
| Time of Day | Concentration of activity at specific hours |
| Velocity | Multiple rapid transfers in short window — smurfing indicator (e.g. 12 transactions in 15 minutes) |
| Micro-Splitting | Many small transactions to multiple wallets — smurfing variant |

**Per-Cluster Actions:**
- **Inspect** — full detail view with transaction list, node connections, risk factors
- **Freeze** — suspend wallets in cluster (⚠️ requires approval workflow in production — one-click freeze in demo is too permissive; a human error could freeze many clusters)
- **Escalate** — routes to Compliance Co-pilot for AML investigation workflow; auto-creates a compliance case

**Activity Timeline:**
- Transaction-level events with timestamps
- Anomaly alerts embedded in timeline

---

### 2.5 Audit Evidence Generator
**URL:** `/audit`
**Purpose:** Auto-generates the FCA audit evidence pack from operational data already held within the platform. Eliminates largely manual audit preparation.

> **Delivery note (Plan Review Meeting):** The original single AUD-1 module has been **split into five focused sub-modules** (AUD-1 through AUD-5) to allow early April delivery of the highest-priority items. AUD-1 and AUD-2 are freed from dependencies on REC and GOV — they can demo 30 April using only SAF-1/SAF-2 output and static configuration data.

| Module | Scope | Demo Target | Dependencies |
|---|---|---|---|
| **AUD-1** | Safeguarding Summary + FCA Reporting Auto-fill | 30 Apr | SAF-1 + SAF-2 data |
| **AUD-2** | Resolution Pack Generator | 30 Apr | None (static config/upload) |
| **AUD-3** | Reconciliation Summary + Transaction Monitoring | 19 Jun | REC-1 + REC-2 complete |
| **AUD-4** | Merchant Risk Analysis Report | 26 Jun | AI-2 complete |
| **AUD-5** | Breach and Incident Reports | 12 Jun | SAF-1 + SAF-2 settled |

---

#### 2.5a AUD-1 — Safeguarding Summary + FCA Reporting Auto-fill
**Demo target:** 30 April (dev starts 23 Apr, 4 dev days)
**Dependencies:** SAF-1 + SAF-2 complete

**Safeguarding Summary section:**
- Coverage ratio history for the reporting period — was threshold maintained?
- Breach events with timestamps, AI-recommended resolutions taken, resolution outcomes
- Daily safeguarding balance vs. requirement chart

**FCA Monthly SCA Returns (PS25/12 requirement):**
- FCA prescribes a 56-question form submitted monthly — entirely manual in current practice
- Platform's "Smart Auto-Populate" pulls from SAF-1 and SAF-2 data: highest/lowest safeguarding requirement within the month, guarantor details (from Governance Hub insurance policies), trust account balances (from open banking APIs)
- Compliance officer reviews pre-filled form, edits where needed, submits

**AI Evidence Compiler:**
- "Initiate AI Evidence Compiler" generates narrative sections from SAF-1/SAF-2 operational data
- Section workflow: generated → reviewed by compliance officer → marked as "Prepared" → exported

---

#### 2.5b AUD-2 — Resolution Pack Generator
**Demo target:** 30 April (dev starts 23 Apr, 3 dev days)
**Dependencies:** None — static configuration data only

> *"This is the easiest module because all this data the company should have and they will give you data pointers."* — Bala, Plan Review Meeting

**Purpose:** Documents the EMI's exit plan in case of administration/liquidation (PS25/12 requirement).

**Implementation approach:** Configuration file / Excel upload with automated report generation. No real-time data required.

**Content (prescribed by PS25/12):**
- Primary and secondary trust account details (bank, IBAN, account type, amount held)
- Custodian details and safeguarding procedures
- Escalation SLAs for administration/wind-down scenario
- Customer e-money distribution plan
- Auto-compiles from uploaded configuration + Governance Hub data

**Export:** Structured resolution pack PDF

---

#### 2.5c AUD-3 — Reconciliation Summary + Transaction Monitoring
**Demo target:** 19 June
**Dependencies:** REC-1 + REC-2 complete

- Multi-scheme reconciliation analysis (BACS, Faster Payments, CHAPS, SEPA, Card Schemes)
- Variance analysis per payment rail
- Transaction monitoring report — wallet detective activity, AML case outcomes
- Auto-generated narrative with AI Evidence Compiler

---

#### 2.5d AUD-4 — Merchant Risk Analysis Report
**Demo target:** 26 June
**Dependencies:** AI-2 (Merchant DNA scoring) complete (02 Jun)

- Risk score distribution across merchant portfolio
- Monitoring actions taken per merchant during the reporting period
- Unacceptable-risk merchant events and outcomes
- SHAP attribution on portfolio-level risk factors

---

#### 2.5e AUD-5 — Breach and Incident Reports
**Demo target:** 12 June
**Dependencies:** SAF-1 + SAF-2 settled in production

- All safeguarding breach incidents (distinct from AML audit trail)
- Per incident: timestamp, threshold crossed, AI-recommended resolution, resolution outcome, time-to-resolve
- Immutable incident log — constitutes FCA evidence trail for breach events

**Export:** Structured board-level PDF covering all five sections

---

### 2.6 Merchant Risk Analyser
**URL:** `/merchant-risk`
**Purpose:** Ongoing risk scoring and monitoring for all merchants onboarded to the EMI. Risk score is first assigned during onboarding and then reassessed on a schedule determined by the risk band.

**Prototype Merchant Portfolio:**
| Merchant | Risk Band | Score |
|---|---|---|
| CryptoXchange | Unacceptable | 13,200 pts |
| QuickPay Solutions | High | 3,310 pts |
| EuroTrade Ltd | Medium | 240 pts |
| SafeShop UK | Low | 60 pts |
| GreenGrocers Online | Low | 60 pts |

**Two Scoring Components:**

**a) Deterministic Risk Assessment Score (rule-based):**
| Risk Factor | Scoring Logic |
|---|---|
| Customer Type | MSB, HVD, etc. = higher base score |
| Business Vintage | < 1 year = elevated score |
| Jurisdiction | High-risk country = elevated score |
| Customer Base Geography | Cross-border, sanctioned regions = elevated |
| Product Complexity | Complex financial products = elevated |
| Transaction Volume | Unusually high volume = elevated |
| Chargeback Rate | High chargeback rate = elevated |

Thresholds (configurable via Threshold Settings):
- High Risk: > 1,000 points
- Unacceptable / Prohibit: > 10,000 points

**b) AI Merchant Risk DNA (AI-derived, independent of submitted documents):**
- Derives score from: website content analysis, Google reviews, financial filings, online sentiment analysis
- Independent of what the merchant declares — used to cross-check and challenge declared information
- SHAP attribution: management quality %, company performance %, market presence %, regulatory history %
- Example challenge: "Customer declared Alice Johnson as UBO; AI DNA scan shows Mark Webb holding 80% ownership"

**AI Risk Narrative:**
- Auto-generated 83% confidence narrative explaining the risk assessment
- Editable by compliance officer

**Safeguarding Impact Indicator:**
- Visualises how this merchant's risk level affects the EMI's overall safeguarding buffer
- High-risk merchants with elevated chargeback exposure directly increase safeguarding requirements

**Monitoring Schedule (risk-driven):**
| Risk Band | Monitoring Frequency |
|---|---|
| Low | Every 12 months |
| Medium | Every 6 months |
| High | Every 3 months |
| Unacceptable | Immediate action / offboarding |

**Actions:**
- No Action Required (low risk)
- Apply Modified Terms (e.g. reduce transaction limit from £5,000 to £1,000)
- Escalate to AML Triage

---

### 2.7 Compliance Co-pilot (AML Investigation)
**URL:** `/compliance-cases`
**Purpose:** AI-assisted AML investigation workspace. Specific to financial crime investigations — NOT for safeguarding breaches (those go to the Audit Generator and incident reports).

**Case Portfolio (prototype):**
| Case | Entity | Severity | Trigger |
|---|---|---|---|
| CASE-4821 | QuickPay Solutions | High | Circular flow + velocity anomaly |
| CASE-4819 | GlobalTrade FX | Medium | Pattern anomaly |

**Case View — 5 aggregated data panels:**
1. KYC Profile (from onboarding — entity details, risk classification)
2. Transaction History (timeline with amounts, counterparties)
3. Wallet Risk Alerts (from Wallet Detective)
4. Merchant Risk Alerts (from Merchant Risk Analyser)
5. AI Decision Summary

**AI Decision Summary (example — CASE-4821):**
- Confidence: 87%
- Risk Level: High
- Recommendation: Escalate
- SHAP key risk drivers: velocity anomaly +34%, safeguarding shortfall +28%, circular flow +18%, high-risk jurisdiction +12%, chargeback spike +8%
- Regulatory Context: references MLR 2017, FCA FG24/1, PS25/12

**Analyst Narrative:**
- AI pre-generates a compliant investigation narrative
- Compliance officer can edit before submission
- Editable text box — not locked

**SAR (Suspicious Activity Report) Generation:**
- "Generate SAR" button auto-drafts the SAR document
- "Escalate to SAR Team" submits to the appropriate internal team
- Workflow is institution-specific (some have dedicated SAR teams; some sit within financial crime teams)
- Note: the platform provides the workflow trigger point; the internal routing is configured during implementation

---

### 2.8 Regulatory Change Scanner
**URL:** `/regulatory-governance`
**Purpose:** Horizon scanning — continuously monitors FCA regulatory updates and assesses their impact on the EMI's existing policies, procedures, and operational processes.

**Recent Updates tracked (prototype):**
| Regulation | Impact Level | Affected Areas |
|---|---|---|
| PS25/12 | High (impact score: 5) | Safeguarding, Reconciliation, Board Reporting |
| AML/CTF Guidance | Medium | Wallet Detective, compliance processes |
| Operational Resilience | Low | Third-Party Risk |

**Per-regulation output:**
- What policies need changing
- What procedures need updating
- What process changes are required
- Suggested actions (e.g. "Update safeguarding reconciliation procedure")
- User can mark each item: "Applied" / "Under Review"

**Impact Assessment Summary:**
- Alternative aggregated view — action counts per regulation, affected modules matrix

**Key differentiator:** Compliance officers do not need to read regulatory documents themselves. The system ingests the document, interprets it in the context of the company's current setup, and outputs specific actionable changes.

---

### 2.9 Threshold Settings (System Configuration)
**URL:** `/thresholds`
**Purpose:** User-configurable alert triggers and scoring thresholds across all modules. Every change is audit-logged (who changed what, when, from/to values).

**Configurable Threshold Groups:**

| Group | Setting | Default | Meaning |
|---|---|---|---|
| Safeguarding | Early Warning | 103% | Alert raised |
| Safeguarding | Hard Breach | 100% | Regulatory breach |
| Safeguarding | Projection Window | 6 hours | Forecast look-ahead |
| Reconciliation | Auto-Match Confidence | 99.5% | Auto-match threshold |
| Reconciliation | Manual Review Floor | 98% | Below this = manual review |
| Reconciliation | FX Tolerance | $0.05 | Accepted FX variance |
| Wallet Detective | Velocity Alert | 15 txns / 10 min | Triggers velocity anomaly |
| Wallet Detective | Circular Flow Hops | 6 | Max hops before circular flow flag |
| Wallet Detective | Micro-Split Threshold | 20 txns / hr | Triggers micro-split flag |
| Wallet Detective | Network Anomaly Score | 0.8 | Triggers cluster alert |
| Merchant Risk | High Risk | > 1,000 pts | High risk band |
| Merchant Risk | Prohibit | > 10,000 pts | Unacceptable / offboard |

Actions: Save, Reset to Defaults (all saves create audit records).

---

### 2.10 Governance Hub
**URL:** `/governance`
**Purpose:** Centralised repository for all PS25/12 governance and oversight controls — insurance/guarantee arrangements, acknowledgement letters, policies and procedures, third-party risk.

#### Tab 1 — Insurance & Guarantee Arrangements
PS25/12 requires: safeguarding insurance or guarantees must pay out promptly in insolvency; must be reviewed every 3 months before expiry; a contingency plan must exist if not renewed.

**Policy Register (prototype):**
| Provider | Coverage | Expiry | Risk Score | Status |
|---|---|---|---|---|
| Lloyd's | £150M | — | — | Valid |
| HSBC | £50M | 30 days | Medium | Expiring soon |
| Barclays | £25M | — | — | Valid |

**AI Feature:** "Validate Coverage (AI/NLP)" — NLP-powered policy clause analysis:
- Reviews uploaded insurance/guarantee documents
- Detects: coverage gaps, missing clauses, non-compliant terms
- Outputs: gap count, specific clause concerns

**Actions:** Upload policy document, Fallback Plan Generator, Export PDF

---

#### Tab 2 — Acknowledgement Letters
PS25/12 requires: the bank holding ring-fenced safeguarding funds must confirm in writing (acknowledgement letter) that it acknowledges holding those funds. Must be renewed at least annually.

**Prototype letter register:**
- 5 letters total: 2 valid, 2 expiring soon, 1 expired
- Per letter: counterparty bank, letter type, expiry date, renewal status
- System alerts on expiry approach
- Actions: Upload, Validate, Track renewal

---

#### Tab 3 — Policies & Procedures
- Integration with SharePoint or document repository
- AI ingests uploaded policy documents, assigns risk scores, tracks document currency
- Review workflow: Draft → Review → Approve → Published
- Prototype: 4 policies, 3 published
- User marks as "Approved" — approval is audit-logged

---

#### Tab 4 — Third-Party Risk
PS25/12 requires EMIs to monitor the financial health and risk profile of the banks holding their safeguarding funds.

**Third-party register (prototype):**
| Entity | Role | Risk Score |
|---|---|---|
| HSBC | Safeguarding bank | Medium |
| Barclays Trust | Custodian | Low |
| Lloyd's | Insurance provider | Low |

- Per entity: risk attributes, renewal dates, associated risk score
- Alerts on deteriorating risk or upcoming renewal

---

## 3. Module 2 — EMI Onboarding

**Hosted separately:** `emi-onboarding.vercel.app` (to be unified under main domain in production)

**Two entry points:**
- Customer Application Portal (self-service)
- Analyst (Compliance Officer) Dashboard (internal review)

---

### 3.1 Customer Application Portal (Self-Service)
**URL:** `/customer`
**Purpose:** Merchant or individual customer-facing portal for submitting onboarding applications with minimal manual data entry.

**Account Types:** Business Account / Individual Account

**8-Step Business Onboarding Wizard:**

| Step | Content |
|---|---|
| 1. Customer Info | Full Name, Email, Phone Number — real-time risk level badge displayed in header (Low/Medium/High) |
| 2. OTP Verification | Phone-based one-time password (SMS) |
| 3. Document Upload | Certificate of Incorporation and other supporting documents — AI extracts data and pre-fills subsequent steps |
| 4. Business Customer Information | Legal entity name, company registration number, directors, shareholders, UBO, employee count, VAT number, registered address |
| 5. Nature of Business | Industry classification (dropdown), primary and secondary business activity, declaration of regulated activity Y/N |
| 6. Transaction Information | Expected monthly incoming/outgoing fund volume, currencies used, target geographies, payment types |
| 7. Connected Individuals | Directors and PSCs (Persons with Significant Control) — each individual: full name, DOB, address, ID document upload |
| 8. Declarations + Currency Selection | Sanctions self-declaration, PEP self-declaration, KYC acknowledgement, compliance declarations, select operating currencies → Submit |

**Key UX:** Progress indicator visible throughout. Risk level badge updates dynamically as data is entered. Designed to minimise manual entry — AI extracts from uploaded documents.

**Individual Account onboarding** — personal KYC workflow with additional fields:
- Occupation: Employed / Self-employed
- Financial Profile: income range, transaction volume, turnover
- Purpose of account (e.g. personal remittance, business payments)
- Source of funds declaration

**Three-Tier Result Classification (applied to all applications):**
| Result | Colour | Routing |
|---|---|---|
| Result A | Green | Auto-ready for analyst approval — straight-through processing |
| Result B | Amber | Review Required — analyst reviews OCR data, screening results, liveness score; may request additional information |
| Result C | Red | Critical Failure — immediate rejection flow; mandatory rejection reason; auto-notify customer |

**Communication Layer:**
- Secure customer portal for document re-upload and additional information requests
- Email notification on status change (received, additional info requested, approved, rejected)
- Document re-upload capability with re-trigger of OCR and screening pipeline

---

### 3.2 Analyst (Compliance Officer) Dashboard
**URL:** `/analyst`
**Purpose:** Internal review workspace for compliance officers. Shows application queues for business and individual account types.

**Queue Metrics:**
- Total Applications / Pending Review / Approved / Rejected (with counts per queue)

**Business Application Queue:** `/analyst/business`

Each application card shows: applicant name, application reference (e.g. BUS-001), status, submission date.

---

### 3.3 Application Detail View
**URL:** `/analyst/business/application/BUS-001`
**Purpose:** Full deep-dive review of a single business application. Five tabs:

#### Tab 1 — Onboarding Summary
- All information submitted by the applicant consolidated
- Business information: nature, transaction profile, volume expectations
- Connected individuals: directors, UBOs, PSCs
- Automated compliance check results (pass/fail/warning for each check)

**Automated Compliance Checks (full list):**
| Check | Data Source | Vendor Required? |
|---|---|---|
| Sanctions Screening (OFAC, UN, EU, HMT) | External KYC/AML provider (e.g. Red Flag, PASS, etc.) | Yes — EMI pays directly |
| PEP Screening | External KYC/AML provider | Yes — EMI pays directly |
| Criminal Background Verification | External KYC/AML provider | Yes — EMI pays directly |
| KYC Document Verification | Internal AI + HMRC/Companies House APIs | No external vendor |
| Companies House Verification | Direct Companies House API (UK) | No — free API |
| Credit & Financial Checks | External credit bureau | Yes — EMI pays directly |
| Director ID Verification | External KYC provider | Yes — EMI pays directly |
| VAT Registration | Direct HMRC API | No — free API |
| Adverse Media Screening | External provider | Yes — EMI pays directly |
| Website & Online Presence | AI web crawler (internal) | No |
| Business Activity Verification | Companies House + internal rules | No |
| Blacklist Check | Internal blacklist + external lists | Partial |
| Regulatory Action History | FCA register API | No |

**Note from meeting:** SEQATO charges only licence fee + implementation fee. All third-party vendor fees (KYC/AML providers) are direct costs to the EMI client. Implementation fee is variable based on the complexity of their existing systems.

#### Tab 2 — Client Risk Assessment
- Same scoring engine as Merchant Risk Analyser in EMI Intel
- Produces: risk score (points), risk band (Low/Medium/High), factor-by-factor breakdown
- Determines monitoring frequency post-onboarding (Low = 12 months, Medium = 6 months, High = 3 months)
- Monitoring plan automatically transferred to Merchant Risk Analyser in EMI Intel when merchant goes live
- Integration hook shown in UI: "This merchant will be monitored in the Merchant Risk Analyzer based on the assigned monitoring frequency (Every 12 months)"

#### Tab 3 — UBO Ownership Mapping
**Purpose:** AI independently validates and visually maps the Ultimate Beneficiary Ownership structure — independently of what the merchant declared.

- Pulls from: public online information, Companies House filings, financial databases
- Maps ownership structure visually (ownership graph)
- Allows compliance officer to identify and challenge discrepancies
- Example: customer declared Alice Johnson as UBO; independent scan shows Mark Webb with 80% ownership → compliance officer challenges the application

#### Tab 4 — Document Verification (AI-Powered)
**Purpose:** Detects fraudulent, altered, or outdated documents submitted by the merchant.

**Level 1 — Internal fraud checks (no external vendor):**
- Date mismatch detection
- Template version checks (outdated document template = flag)
- Reference number format validation
- Cross-check against known document structural standards

**Level 2 — Source API checks:**
- HMRC database validation (direct API — no external vendor needed in UK)
- Companies House registration cross-check
- No external fraud detection agency needed for standard UK document checks

**Output:** Document authenticity score with specific fraud indicators listed. Compliance officer uses this to request additional documents or reject the application.

#### Tab 4b — Liveness & Identity Verification
**Purpose:** Biometric verification to confirm the person submitting the application matches the identity documents provided. Required for individual accounts and for connected individuals (directors, PSCs) in business applications.

**Functional Requirements:**
- **Face Match vs ID:** AI compares live selfie/photo against the uploaded identity document (passport, driving licence, ID card)
- **Liveness Detection:** Detects whether the submitted image is a live person vs. a printed photo or screen replay
- **Confidence Score:** Biometric match confidence percentage output (e.g. 97.3% match)
- **Analyst Override:** If automated liveness check is inconclusive, the compliance analyst can manually review and override the decision (with mandatory justification logged)

**Failure Routing:**
- Liveness check fail → Result C (Red) — rejected with reason
- Low confidence match → Result B (Amber) — escalated to analyst for manual review
- High confidence match → continues to risk scoring

---

#### Tab 5 — Risk Journey (Risk-Adaptive KYC/KYB Engine)
**Purpose:** Shows how the system dynamically adjusted document requests during the application process based on detected risk signals.

- If early-stage documents appeared suspicious or incomplete, additional documents were automatically requested
- Example: "Bank statement uploaded — one month showed suspicious transaction patterns — system requested 3 additional months of statements"
- Full history of requests and outcomes displayed
- Compliance officer can see the complete evidence chain

**Outcome Actions:**
- **Request Additional Information** — sends request back to applicant
- **Approve** — merchant enters Merchant Risk monitoring cycle
- **Reject** — with mandatory narrative justification
- All actions create immutable audit records

---

## 4. Module 3 — EMI Sales (EMI-Self)
**URL:** `/emi-sales`
**Purpose:** AI-driven commercial intelligence for the EMI — identifies revenue risk (customer churn) and revenue opportunity (upsell/cross-sell). Directly addresses the I-BAN cost issue: every UK EMI customer has an I-BAN, and EMIs pay the Bank of England per active I-BAN whether or not the customer transacts — so dormant wallets are a direct cost with no revenue.

**Platform KPIs:**
| KPI | Prototype Value |
|---|---|
| Total Customers | 4 |
| % At Risk | 50% |
| Revenue at Risk | £411K |
| Upsell Pipeline | £152K |
| 30-Day Conversion Rate | 62% |

---

### 4.1 Customer Portfolio View
**Per-customer health summary:**
- Health Score (0–100)
- Churn Probability (%)
- Revenue Tier
- Monthly Revenue (£)
- Account Manager assigned

---

### 4.2 Customer 360 View
**Per-customer detailed view:**
- Health Score, Churn Probability, Lifetime Value, Customer Segment
- **Historical Activity Charts (monthly):** transaction volume, login frequency, product count
- Trend interpretation: "October to March — trend trending upwards, no significant reduction in logins, transaction volume upwards → low churn risk"

---

### 4.3 AI Action Centre — Retention

**Triggered by:** declining health score, falling login/transaction trends

**Available Actions:**
| Action | Predicted Outcome | Revenue Estimate |
|---|---|---|
| Retention Monitoring | 5% retention uplift | Based on current monthly revenue |
| Loyalty Reward | Increased engagement | Revenue estimate shown |
| Re-engagement Campaign | Reactivation of dormant wallets | Revenue estimate shown |

Each action shows: predicted retention uplift %, projected revenue from executing the action.

**"Launch Campaign" button:** Sends a message to the merchant/customer recommending the action.
- ⚠️ In production: this button will likely trigger an internal workflow (sales team, customer communications team) rather than a direct message. The exact workflow is institution-specific and configured during implementation.

---

### 4.4 Revenue Opportunities — Upsell & Cross-Sell

**AI-suggested products per customer:**
| Product | Revenue Estimate | Confidence |
|---|---|---|
| FX Hedging | £12K/year | 78% |
| Multi-currency IBAN | £8.5K/year | 65% |
| (Additional products) | — | — |

Each opportunity: product name, revenue estimate per year, conversion probability, and a "Launch Campaign" button.

**Basis of recommendations:** AI analyses historical transaction behaviour to identify which products the customer is likely to need but not yet using.

---

## 5. Complete Integration Architecture

| Integration | Direction | Protocol | Notes |
|---|---|---|---|
| Visa scheme data | Inbound | Batch file (own format) | Charged separately per scheme |
| Mastercard scheme data | Inbound | Batch file (own format) | Charged separately per scheme |
| UK Faster Payments data | Inbound | Batch file | Charged separately |
| SEPA data | Inbound | Batch file | Charged separately |
| Open banking / bank APIs | Inbound | REST API | For safeguarding balance pulls (live) |
| KYC/AML provider (Red Flag, Passfort, etc.) | Outbound | REST API (sandbox for demo) | EMI pays vendor directly; SEQATO charges implementation |
| Companies House (UK) | Outbound | Free REST API | No vendor needed |
| HMRC VAT Register | Outbound | REST API | No vendor needed |
| FCA reporting API | Outbound | Prescribed form / API | Monthly SCA return submission |
| FCA Register | Inbound | REST API | For regulatory action history checks |
| SharePoint / document store | Bidirectional | API | For Governance Hub policies section |
| Open Banking (bank balances) | Inbound | Open Banking API | For trust account / reserve account balance pulls |
| Google / web sources | Outbound | Web crawl | For AI Merchant Risk DNA (sentiment, reviews, filings) |

**Pricing model:**
- SEQATO charges: licence fee + implementation/integration fee (variable, assessed per client)
- All third-party vendor fees: direct costs to the EMI client
- Integrations are scoped individually (some clients have existing systems; others need full builds)

### Risk Profile Feedback Loop (Cross-System)

A continuous feedback loop keeps customer risk profiles current across all three pillars:

```
EMI Onboarding
  └─ Customer Risk Profile (initial score, monitoring frequency)
       ↓
EMI Intelligence
  ├─ New risk signals (Wallet Detective alerts, Merchant Risk reassessment)
  ├─ Compliance Copilot Decisions (case escalations, SAR outcomes)
  └─ Updated Customer Risk Profile
       ↓ (risk profile update propagated back)
EMI Intelligence (re-scored monitoring frequency)
EMI Sales (churn/health score refreshed with new risk signals)
```

**Implementation requirement:** When a Compliance Copilot case is closed, escalated, or results in a SAR filing, the underlying customer/merchant risk profile must be updated automatically. The updated profile then feeds back into the Intelligence monitoring schedule and the Sales churn/health model.

### AI Model Taxonomy (Cross-System)

| Model Type | Module | Use Case |
|---|---|---|
| ARIMA (time series) | Safeguarding Breach Predictor | Hour-by-hour coverage forecasting |
| Monte Carlo simulation | Scenario Lab / Forecast Simulator | Coverage what-if scenario modelling |
| Graph / Network Analysis | Wallet Detective | Suspicious cluster detection, circular flow, micro-splitting |
| Graph / Ownership Mapping | UBO Verification (Onboarding) | Ownership structure validation |
| Classification Models | EMI Sales — Churn Predictor | Customer churn probability |
| NLP / LLM | Compliance Co-pilot, Regulatory Change Scanner | SAR narrative generation, policy impact assessment |
| SHAP (Explainability) | All AI modules | Feature attribution on every AI output |

**Explainability requirement (all modules):** Every AI output must expose: (1) SHAP feature attribution %, (2) confidence level, (3) data sources used, (4) applicable threshold reference. No black-box outputs permitted.

### AI Cold-Start Strategy (confirmed Plan Review Meeting)

Every client's model is trained on their own data post-onboarding — not pre-loaded with generic weights. SEQATO delivers a **pre-built, trainable model infrastructure** using synthetic data so the pipeline is production-ready from day one.

**Four-layer initialisation approach:**
| Layer | Description |
|---|---|
| **Layer 1 — TSG historical data** | Anonymised aggregate patterns from TSG's existing client base provide a starting prior for model weights |
| **Layer 2 — Synthetic data generation** | Statistically representative synthetic transaction and merchant datasets — used across SIT, UAT, and model development. FCA-protected real data is **never** used in testing environments |
| **Layer 3 — Rule-based bootstrap + shadow mode** | Deterministic rules run in production; ML model runs in parallel (shadow mode) — predictions logged but not acted on until confidence is validated against real client data |
| **Layer 4 — External signals (AI-2 only)** | Merchant DNA score draws from external sources (Companies House, Google, HMRC) available from day 1 — no client transaction history required |

**MLflow model registry stages:** Staging → Shadow → Production. Each stage requires validation gate before promotion. SHAP explainability verified at each stage.

---

## 6. Data Model

```
EMI_FIRM
  ├── has many → SAFEGUARDING_ACCOUNTS
  │     ├── bank_partner, account_type (trust/reserve), balance, currency
  │     └── daily_balance_snapshots → drives COVERAGE_RATIO calculation
  │
  ├── processes → TRANSACTIONS
  │     ├── scheme (Visa|MC|FPS|SEPA), reference, amount, currency, timestamp
  │     ├── reconciliation_status (matched|pending|unmatched|investigate)
  │     ├── confidence_score (0–100%)
  │     └── linked_wallet_id
  │
  ├── owns → WALLETS
  │     ├── wallet_id, iban, owner_id, balance, status (active|dormant|frozen)
  │     ├── transaction_velocity (txns/min)
  │     └── belongs_to → WALLET_CLUSTER
  │           ├── cluster_id, risk_score (0–100%), pattern_type
  │           ├── status (active|frozen|escalated)
  │           └── linked_case_id
  │
  ├── onboards → CUSTOMERS (Individual + Business)
  │     ├── entity_type, contact_details, kyc_status, risk_band
  │     ├── compliance_checks[] (type, outcome, source, timestamp)
  │     ├── documents[] (type, upload_date, authenticity_score, fraud_flags[])
  │     ├── connected_individuals[] (role: director|UBO|PSC)
  │     └── onboarding_outcome (approved|rejected|pending) + audit_trail
  │
  ├── monitors → MERCHANTS
  │     ├── merchant_id, industry, jurisdiction, risk_score, risk_band
  │     ├── scoring_factors[] (factor, points, explanation)
  │     ├── ai_dna_score (from web/reviews/filings), ai_narrative
  │     ├── chargeback_rate, transaction_volume
  │     ├── monitoring_frequency (months), next_review_date
  │     └── safeguarding_impact_indicator (contribution to EMI's coverage buffer)
  │
  ├── investigates → COMPLIANCE_CASES
  │     ├── case_id, entity, severity (High|Medium|Low), status, regulatory_refs[]
  │     ├── linked_wallet_cluster_id, linked_merchant_id
  │     ├── ai_decision (confidence, risk_level, recommendation)
  │     ├── shap_drivers[] (factor, % attribution)
  │     ├── analyst_narrative (editable text)
  │     └── outcome (SAR_filed|escalated|closed) + audit_log
  │
  ├── governs → GOVERNANCE_DOCUMENTS
  │     ├── insurance_policies[] (provider, coverage_amount, expiry, risk_score, gap_flags[])
  │     ├── acknowledgement_letters[] (bank, letter_type, expiry, renewal_status)
  │     ├── policies_procedures[] (doc_name, status: draft→review→approve→publish, risk_score)
  │     └── third_party_risks[] (entity, role, risk_score, renewal_date, risk_attributes[])
  │
  ├── generates → AUDIT_REPORTS
  │     ├── report_period, sections[], approval_status, export_url
  │     ├── fca_sca_return (auto-populated 56-question form, submission_date)
  │     ├── resolution_pack (trust_accounts[], distribution_plan)
  │     └── audit_trail[] (event, user, timestamp, before_value, after_value) — IMMUTABLE
  │
  ├── tracks_commercial → COMMERCIAL_CUSTOMERS
  │     ├── customer_id, health_score (0–100), churn_probability (%)
  │     ├── lifetime_value, monthly_revenue, revenue_tier
  │     ├── historical_activity[] (month, tx_volume, logins, product_count)
  │     ├── ai_actions[] (type, predicted_uplift, revenue_estimate, status)
  │     └── revenue_opportunities[] (product, revenue_estimate, confidence, status)
  │
  └── configures → THRESHOLDS
        ├── module (safeguarding|reconciliation|wallet_detective|merchant_risk)
        ├── setting_name, current_value, default_value
        └── change_log[] (user, from_value, to_value, timestamp) — IMMUTABLE
```

---

## 7. Technical Architecture

### Frontend
| Concern | Technology | Evidence |
|---|---|---|
| Framework | React 18 | `__reactContainer` DOM internals confirmed |
| Build Tool | Vite | Asset naming: `index-BU2aSH4f.js`, `index-C1cS_uzR.css` |
| Router | React Router v6 | Client-side SPA, clean path routing |
| UI Components | Radix UI + custom design system | `[data-radix-scroll-area-viewport]` confirmed |
| Styling | Custom CSS + utility classes (Tailwind-like) | Dark theme default, light mode toggle |
| Internationalisation | i18next | Locale: `en-GB` confirmed |
| Analytics | Mixpanel | `mp_2224309afe0479377604f6a40bc49bb9_mixpanel` localStorage key confirmed |
| Charts | Custom SVG/Canvas | Safeguarding gauge, coverage forecast chart, reconciliation pulse |

### Deployment
- Main app: `tsg-360emi-ai.thesculptors.pro` — likely Vercel or Netlify
- Onboarding app: `emi-onboarding.vercel.app` — separate Vercel deployment
- ⚠️ Split deployment creates navigation fragmentation; should be unified under one domain in production

### AI/ML Stack (Inferred from UI and Meeting)
| Capability | Location | Method |
|---|---|---|
| Safeguarding breach forecasting | Safeguarding module | Time-series predictive model + SHAP explainability |
| Reconciliation matching | Scheme Reconciliation | Fuzzy matching with confidence scoring |
| Financial crime graph analysis | Wallet Detective | Graph Neural Network / community detection algorithms |
| Policy/document NLP | Governance Hub | NLP clause extraction and gap analysis |
| Audit narrative generation | Audit Generator | Generative AI (LLM) for narrative text |
| KYC document intelligence | Onboarding | OCR + document intelligence (form pre-fill) |
| Document fraud detection | Document Verification | Rules + ML classification |
| Merchant risk DNA | Merchant Risk | Web scraping + sentiment analysis + ML scoring |
| AML investigation | Compliance Co-pilot | Composite scoring + LLM-generated narrative |
| Churn prediction | EMI Sales | Time-series ML on transaction/login behaviour |
| Upsell recommendation | EMI Sales | Collaborative filtering / behaviour-based recommendation |

**Explainability standard:** SHAP (SHapley Additive exPlanations) used throughout — every AI score has feature attribution showing which factors contributed and by what percentage. This is a first-class design principle, not an afterthought.

### Authentication (Production Requirements)
- Demo app: no authentication required (preview mode)
- Production: OAuth 2.0 / OIDC + MFA mandatory
- RBAC required for: Freeze actions (approval workflow), SAR generation, threshold changes, audit export
- Role definitions needed: Board, Compliance Officer, Analyst, Operations, Risk, Sales, Admin

---

### Deployment Model (confirmed Plan Review Meeting — 6 Apr 2026)

**No multi-tenancy.** Each EMI client gets a **separate, isolated full-stack deployment** (not a shared multi-tenant SaaS). Rationale: FCA regulation, data sovereignty, and client data isolation requirements make multi-tenancy impractical for this domain.

| Concern | Approach |
|---|---|
| Deployment unit | One full stack per EMI client — all services, databases, and infrastructure |
| Configuration | Helm chart parameterised via `values.yaml` — client-specific settings (domain, DB credentials, scheme integrations, thresholds) |
| Identity | One Keycloak realm per deployment — no shared auth layer |
| Database | No shared PostgreSQL; no `tenant_id` columns or Row-Level Security (RLS) |
| Isolation | Full network and data isolation between clients by design |

**Integration/Customisation Layer (from Swathi's architecture review):**
- The architecture must explicitly separate **stable core** (compliance rules, AI models, reconciliation logic) from **client-specific integration layer** (adapters, data transforms, API connectors).
- Estimated 50–60% of integration components vary per client (legacy systems, bank data formats, deployment constraints).
- A **questionnaire-based client onboarding process** captures the client's environment and configures the integration layer accordingly.

**Four integration adapter types (Apache Camel):**
| Adapter Type | Use Case |
|---|---|
| SFTP Batch | Scheme batch file ingestion (Visa, MC, BACS, SEPA) |
| REST/Webhook | Open banking APIs, Companies House, HMRC, FCA Register |
| JDBC | Legacy client databases with direct SQL access |
| MQ | Message queue connectors for clients with existing middleware |

**Kafka scope:** Internal microservice messaging **only** — Kafka is NOT used for customer transaction data ingestion. Batch file ingestion (SFTP) is a separate integration path. The two data flows are fully independent.

---

## 8. UX & Design Analysis

### Strengths
| Area | Detail |
|---|---|
| Visual design | Dark theme with orange accent — professional fintech aesthetic, consistent iconography |
| Information density | High data density without clutter; KPI tiles with trend indicators immediately scannable |
| Explainability UX | SHAP chart "click to explain" on every AI-driven number — outstanding UX for regulatory accountability |
| Smart Action Feed | Cross-module alert aggregation on the Intelligence Hub reduces context switching |
| Onboarding wizard | 8-step progress indicator with real-time risk badge — clean, guided flow |
| Workflow integration | Every module connects to adjacent modules (e.g. Wallet Detective → Compliance Co-pilot → SAR) |

### Gaps & Issues Identified
| Gap | Impact | Recommendation |
|---|---|---|
| Fragmented deployment | EMI Onboarding on separate domain breaks unified navigation and SSO | Unify under `tsg-360emi-ai.thesculptors.pro/onboarding` |
| No global search | Can't search for a transaction, customer, or case across modules | Add global command palette (Cmd+K) |
| No date range filters | Historical trend analysis not possible from dashboards | Add date range selectors on Intelligence Hub and Reconciliation |
| No notification centre | Bell icon appears decorative; Smart Action Feed is ephemeral | Build persistent notification inbox |
| EMI Sales has no sidebar | Navigation inconsistency vs. EMI Intel | Add consistent left sidebar |
| No RBAC visible | "Freeze" is one-click — dangerous in production | Design approval workflows for destructive/sensitive actions |
| No mobile/responsive design | Compliance officers need mobile access to Intelligence Hub | Responsive layout for at least KPI tiles and alerts |
| No workflow automation | Threshold breaches require manual response | Allow pre-approved auto-actions (e.g. auto top-up on safeguarding breach) |

---

## 9. Security & Compliance Indicators

### Compliance Coverage
| Regulation | Coverage in Platform |
|---|---|
| FCA PS25/12 | Full — safeguarding, reconciliation, FCA returns, audit packs, governance hub, acknowledgement letters, resolution pack |
| MLR 2017 (AML/CTF) | Full — wallet detective, compliance co-pilot, SAR generation |
| FCA FG24/1 | Full — AML guidance referenced in compliance cases |
| GDPR / UK GDPR | Partial — PII collected in onboarding; no visible data retention/erasure UI |
| KYC/AML screening standards | Full — OFAC, UN, EU, HMT sanctions; PEP; criminal; adverse media |

### Security Practices (Visible)
- OTP phone verification in onboarding
- "Bank-Grade Security" and "Secure & Encrypted" badges (claims)
- Immutable audit logs (write-once event trail)
- All threshold changes audit-logged
- HTTPS on both domains

### Security Gaps (Not in Demo, Required for Production)
- MFA for compliance officer/analyst access
- RBAC with approval workflows for sensitive actions
- API key management and OAuth scopes
- UK GDPR data retention policy and right-to-erasure process
- Session timeout controls
- Data masking in non-production environments

---

## 10. Business Context & Proposal Requirements

### TSG's Required Plan Format
For **every feature**, the delivery plan must include these columns:

| # | Column | Notes |
|---|---|---|
| 1 | Feature name | Clear, scoped feature name |
| 2 | BA story + requirement | With start and completion dates for requirement sign-off |
| 3 | TSG sign-off (pre-dev) | TSG approves the BA story before development begins |
| 4 | Dev start date | |
| 5 | Dev completion date | |
| 6 | Internal integration testing start | |
| 7 | Internal integration testing completion | |
| 8 | TSG UAT start | |
| 9 | TSG UAT completion | |
| 10 | Promote to demo/integration environment | |
| 11 | TSG demo environment testing | |
| 12 | NFT testing start + completion | NFT evidence verified by TSG — may be submitted to banks as compliance certificate |
| 13 | VAPT start + completion + issues | |

**Acceptable formats:** Excel, MS Project, or similar — PDF not required.

### Key Business Rules from Meeting
1. **PS25/12 modules must go live before 7 May 2026** — this is a hard regulatory deadline, non-negotiable.
2. **Priority flexibility is required** — if a customer arrives wanting PS25/12 + onboarding before full onboarding phase is complete, the team must be able to reprioritise.
3. **TSG wants SEQATO to push back** — SEQATO should advise on workflow design (e.g. approval flows, role permissions) based on financial services experience.
4. **Weekly delivery every Friday** — demo + delivery report to TSG.

### Revenue Model (per client/month)
| Features Active | Monthly Revenue |
|---|---|
| PS25/12 features only | ~£1,500 |
| Full EMI Intel | ~£4,000 |
| EMI Intel + Onboarding | ~£8,000 |
| All three modules | Higher (TBC) |

### SEQATO Commercial Model
- Charges: licence fee + implementation/integration fee (scoped per client)
- All third-party costs (KYC providers, scheme integration fees, I-BAN fees) are direct costs to the EMI client
- Integration fees are variable — assessed per client based on their existing systems

---

---

## 11. Complete Story List

### Sprint 0 — Foundation (All Tiers)
| Story ID | Title | Owner | Notes |
|---|---|---|---|
| S0-1 | RBAC / Authentication Framework | Dev Lead | Keycloak + Spring Security; deployed before any stream starts |
| S0-2 | SHAP Attribution Library & Schema | Python Dev | Shared explainability layer used by all AI modules |
| S0-3 | Batch File Ingestion Framework | DevOps + Java Dev | Apache Camel base routes for SFTP/REST/JDBC/MQ adapters |
| S0-4 | Core Data Model & Shared Database Schema | Dev Lead + Java Dev | PostgreSQL base schemas + Flyway migration framework |

---

### 🥈 Silver Tier — Core PS25/12 Compliance (£81,000/yr)

| Story ID | Title | Module | Priority |
|---|---|---|---|
| SAF-1 | Safeguarding Balance Monitor + Breach Predictor | Safeguarding | P1 — April |
| SAF-2 | Safeguarding Reconciliation Engine (Internal + External) | Safeguarding | P1 — April |
| REC-1 | Scheme Reconciliation — BACS & Faster Payments | Reconciliation | P1 — April |
| REC-2 | Scheme Reconciliation — CHAPS, SEPA & Card Schemes | Reconciliation | P1 — April |
| REC-3 | Intelligence Hub Dashboard + RBAC Management UI | EMI Intel | Silver — dashboard is required for all Silver clients |
| AUD-1 | Safeguarding Summary + FCA Reporting Auto-fill | Audit | P1 — April |
| AUD-2 | Resolution Pack Generator | Audit | P1 — April |
| AUD-3 | Reconciliation Summary + Transaction Monitoring Report | Audit | Silver |
| AUD-5 | Breach and Incident Reports | Audit | Silver |
| GOV-1 | Governance Hub — All 4 Tabs (PS25/12 Controls) | Governance | Silver |

---

### 🥇 Gold Tier — All Silver + Risk + Onboarding (£162,000/yr)

| Story ID | Title | Module | Notes |
|---|---|---|---|
| AI-1 | Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate | EMI Intel | AML graph analysis |
| AI-2 | Merchant Risk Analyser (Full Module) | EMI Intel | Rule-based + DNA scoring |
| OB-1 | Onboarding Wizard (8-step) + OTP + Document Upload & AI Extraction | Onboarding | ⚠️ Deployed as one unit with OB-2/3 |
| OB-2 | 13 Automated KYC/KYB Checks + Risk Journey + UBO Ownership Mapping | Onboarding | ⚠️ Deployed as one unit with OB-1/3 |
| OB-3 | Analyst Dashboard + Onboarding Status Pipeline | Onboarding | ⚠️ Deployed as one unit with OB-1/2 |

> **OB-1, OB-2, OB-3 cannot be released independently.** All three are activated together as a single onboarding suite when a client upgrades to Gold.

---

### 💎 Platinum Tier — Full Platform + AI + Co-Pilot (£324,000/yr)

| Story ID | Title | Module | Notes |
|---|---|---|---|
| AUD-4 | Merchant Risk Analysis Report | Audit | Depends on AI-2 data model |
| GOV-2 | Regulatory Change Scanner (NLP) | Governance | AI-powered horizon scanning |
| GOV-3 | Compliance Co-pilot — SAR Generator + AML Case Workflow | Compliance | Full AI investigation workspace |
| AI-3 | EMI Sales — Customer Portfolio + Churn Predictor + SHAP Layer | EMI Sales | ML model; cold-start with synthetic data |
| SAL-1 | Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics | EMI Sales | Collaborative filtering recommendation |
| PS25-4 | Scenario Lab / Forecast Simulator + Threshold Settings | Safeguarding | Advanced what-if modelling |

---

### Summary

| Tier | Stories | Cumulative Total |
|---|---|---|
| Sprint 0 (Foundation) | 4 | 4 |
| Silver | 10 | 14 |
| Gold | 5 | 19 |
| Platinum | 6 | 25 |
| **Total** | **25** | |

---

*Combined from: Meeting recordings (2 Apr 2026) + Live prototype analysis (5 Apr 2026) + Plan Review Meeting (6 Apr 2026)*

**Last updated:** 6 April 2026 — applied Plan Review Meeting decisions: revised delivery priority, AUD split (AUD-1 to AUD-5), SAF-1/SAF-2 parallel development, transaction type definitions (WALLET_IN/OUT/TO_WALLET), no multi-tenancy deployment model, integration/customisation layer architecture, AI cold-start strategy, commercial tier-based deployment (Silver/Gold/Platinum), final story list.
*For internal SEQATO use — development planning and proposal finalisation*
