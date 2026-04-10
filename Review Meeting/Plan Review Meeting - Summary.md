# TSG 360 EMI — Plan Review Meeting Summary

**Date:** 6 April 2026 (Easter Monday — public holiday UK & Poland)
**Participants:** Bala (TSG), Swathi (TSG), Robin (SEQATO), Sudip (SEQATO), Rohit (SEQATO), Shyam (SEQATO)
**Absent:** Chris (TSG — public holiday)
**Recording:** Plan Review Meeting.webm

---

## 1. Opening — Tone and Purpose

Bala opened by thanking SEQATO for the quality and depth of the plan, acknowledging it was prepared over the weekend.

> *"The plan was quite thorough and quite detailed actually. It gave the right level of confidence to myself and my team to understand that you guys have spent the time in depth to understand what needs to be delivered."*

He emphasised this was **not** a vendor selection meeting but a collaborative session to make the plan stronger before a final vendor decision the following day (7 April). TSG's philosophy: *"We always want to support the right vendor to be successful — we see this as one team."*

---

## 2. Context: New Global Compliance Partnership — Major Sales Development

Bala revealed a significant business development that changes the sales strategy and therefore the delivery priorities:

- A **global compliance firm** has agreed a partnership with TSG to take the 360 EMI product to **200+ clients across UK, Canada, and UAE**.
- This firm's core business is **compliance outsourcing for EMIs** — they own the compliance function for a large number of EMI clients, meaning TSG's product reaches a pre-sold audience.
- **Canada**: Similar safeguarding regulations to UK (different parameters, same mechanism). The partner has **100 EMI clients in Canada alone** — a significant untapped market.
- The partner's **safeguarding specialist** (UK-based) will join TSG this week post-holidays to advise on fine-tuning features.
- Bala's view: *"Already 80% of the sales is done — they just need to find a budget and fit it into the tool."*

**Implication for the project:** This partnership changes the priority of what must be delivered first, since the partner's primary focus is **safeguarding** and **compliance outsourcing** — not onboarding.

---

## 3. Priority Changes — Bala's Feedback on the Delivery Plan

Bala walked through the Delivery Plan sheet, focusing on **Column M (TSG Demo Sign-off date)** as the key date — this is what goes to the client demo environment.

### 3.1 SAF-1 and SAF-2 — Must Complete Together in April (Same Demo Date)

**Original plan:** SAF-1 demo 30 Apr → SAF-2 demo 27 May (sequential)
**Decision:** Both demo **30 April** — run in **parallel from 10 April**.

**Reason:** SAF-1 (balance monitor) and SAF-2 (reconciliation engine) are **functionally coupled**. You cannot confirm safeguarding compliance without reconciling the balances. Without SAF-2, SAF-1 alone cannot confirm whether the safeguarding limit is being maintained because the balance has not been reconciled.

> *"SAF-1 cannot go live without SAF-2. These two need to go exactly on the same date."*

From a **development perspective**, SAF-1 and SAF-2 are technically independent — SAF-2 is a two-number reconciliation (balance vs. safeguarding requirement) and does not depend on the transaction-level work in SAF-1. Stream A has 2 Java developers — one takes SAF-1, the other takes SAF-2, both starting 10 April and targeting the same 30 April demo.

**Plan update applied:**

| Field | SAF-2 Before | SAF-2 After |
|-------|-------------|-------------|
| BA Start | 01 May | 07 Apr (parallel with SAF-1) |
| Dev Start | 06 May | 10 Apr (parallel with SAF-1) |
| Dev Complete | 19 May | 22 Apr |
| TSG Demo Sign-off | 27 May | **30 Apr** (same as SAF-1) |

---

### 3.2 AUD-1 — Split into Five Sub-modules (AUD-1 to AUD-5)

**Original plan:** AUD-1 as a single "Audit Evidence Generator" module, demo June.
**Decision:** Split into 5 focused modules. **AUD-1 and AUD-2 must demo in April.**

Bala walked through the FCA audit evidence generator screens and defined the split:

| Module | Content | Demo Target | Dependencies |
|--------|---------|-------------|-------------|
| **AUD-1** | Safeguarding Summary + FCA Reporting Auto-fill | **30 Apr** | SAF-1 + SAF-2 data only |
| **AUD-2** | Resolution Pack Generator (config / data upload) | **30 Apr** | None — static data, config file |
| **AUD-3** | Reconciliation Summary + Transaction Monitoring Report | 19 Jun | REC-1 + REC-2 complete |
| **AUD-4** | Merchant Risk Analysis Report | 26 Jun | AI-2 complete (02 Jun) |
| **AUD-5** | Breach and Incident Reports | 12 Jun | SAF-1 + SAF-2 complete |

**Key decisions on each module:**

**AUD-1 (Safeguarding Summary + FCA Auto-fill):** Reads SAF-1/SAF-2 data and auto-populates the FCA PS25/12 safeguarding return. Development starts 23 Apr (after SAF-1/2 complete), 4 dev days, demo 30 Apr. BA can be done upfront in 07-09 Apr alongside SAF-1/2 BA.

**AUD-2 (Resolution Pack):** Contains process data only — primary/secondary trust accounts, custodian details, escalation SLAs, safeguarding procedures. No real-time data required. Bala confirmed this can be implemented as a **configuration file / Excel upload** with automated report generation.
> *"This is the easiest module because all this data the company should have and they will give you data pointers."*
3 dev days. Starts 23 Apr, demo 30 Apr.

**AUD-3 (Reconciliation Summary + Transaction Monitoring):** Depends on REC-1 and REC-2 being complete. Includes multi-scheme reconciliation analysis and transaction monitoring reports per payment rail. Starts June, demos 19 Jun.

**AUD-4 (Merchant Risk Analysis Report):** Pulls from AI-2 merchant risk scoring. Can only be built after AI-2 data model is locked and demo'd (02 Jun). Demos 26 Jun.

**AUD-5 (Breach and Incident Reports):** Draws from SAF-1/2 breach predictor data. Starts late May after SAF-1/2 are settled in production. Demos 12 Jun.

**Why the original AUD-1 was in June:** The monolithic AUD-1 depended on SAF-1, SAF-2, GOV-1, REC-1, and REC-2 all being complete. By splitting, AUD-1 and AUD-2 are freed from those dependencies and can be delivered in April using only SAF-1/SAF-2 output data and static configuration.

**Action applied:** Delivery Plan updated — AUD-1 and AUD-2 inserted with April dates; AUD-3, AUD-4, AUD-5 added as new rows with sequential dates.

---

### 3.3 REC-2 — Bring Forward, Ahead of Onboarding

**Current plan:** REC-2 (CHAPS, SEPA, Cards) in May; Onboarding from April.
**Required:** REC-2 brought forward; Onboarding deprioritised.

**Reason:** The global compliance partner has advised TSG that:
- The **onboarding market is crowded** — long sales cycles.
- Their go-to-market strategy is to **enter clients via safeguarding and reconciliation** (biggest pain points) and **upsell onboarding later** (3-4 months after go-live when the client is settled).

> *"The sales length of that onboarding will be taking time. Rather their strategy is go into the company via safeguarding and reconciliation."*

**Action:** REC-2 priority raised. Onboarding dates relaxed.

---

### 3.4 AI-3 and SAL-1 — Bring Forward as USP

**Current plan:** AI-3 (Churn Predictor) in June; SAL-1 (Upsell Engine) in July.
**Required:** Both brought forward — they are the primary **differentiator for clients who already have safeguarding/reconciliation solutions**.

**Reason:** Not all target clients need safeguarding help. Companies who already have a compliance solution will not buy safeguarding modules — but the **churn predictor and upsell/sales analytics are unique selling points** that can penetrate these accounts. These are the commercial intelligence features that no compliance tool currently offers.

> *"The differentiator that we have to show is row 37 and 45. If they already have a solution, this is our penetration point. This is the USP."*

**Action:** AI-3 and SAL-1 to be reprioritised and brought forward in the timeline.

---

### 3.5 Revised Priority Order (Bala's Summary)

| Priority | Features | Target | Rationale |
|----------|---------|--------|-----------|
| **1 — April (absolute must)** | SAF-1, SAF-2, REC-1, REC-2, AUD-1, AUD-2 | April demo | FCA compliance core. SAF-1+SAF-2 demo together. REC-1+REC-2 alongside. AUD-1+AUD-2 immediately after SAF/REC complete. This is the full compliance evidence bundle — safeguarding, reconciliation across all major rails, FCA return, and resolution pack. |
| **2 — Next priority** | AI-3, SAL-1 | Brought forward | USP for clients who already have compliance tools. Differentiator to penetrate accounts that don't need safeguarding help. |
| **3** | Governance (GOV-1, GOV-2, GOV-3) | After AI-3/SAL-1 | Important but not the immediate sales driver for the global compliance partner. |
| **4 — Last** | Onboarding (OB-1, OB-2, OB-3) | Last | Crowded market; sales strategy is to enter via safeguarding/reconciliation and upsell onboarding 3-4 months after initial deployment. |

> *"SAF-1, SAF-2, AUD-1, AUD-2 is an absolute April killer. I don't think you should work on anything else to do that. Then your next focus should be AI-3 and SAL-1. Then governance. Keep onboarding as the last priority."*

**Note — REC-1 and REC-2 inclusion in Priority 1:** Bala explicitly stated that when a client buys safeguarding they will also buy reconciliation — *"they want you to measure the safeguarding and reconciliation comes part of the measurement"*. REC-1 (BACS + Faster Payments) and REC-2 (CHAPS, SEPA, Card Schemes) must therefore complete alongside SAF-1+SAF-2 as part of the same April delivery. Together with AUD-1 (FCA Safeguarding Return) and AUD-2 (Resolution Pack), this forms the complete FCA PS25/12 compliance evidence bundle that the global compliance partner will take to their 200+ clients.

---

## 4. AI / ML Model Strategy

Discussion on how AI features (AI-3 — Churn Predictor, SAL-1 — Upsell Engine) handle the cold-start problem:

**TSG's view:**
- Every client's model must be trained on **their own data** — a generic pre-trained model won't work per se.
- Training happens **after the client is onboarded** — not on day one.
- Clients understand this: nobody expects a working churn model from day one.

**What SEQATO must deliver:**
- A **pre-built, trainable model** using synthetic data — so the infrastructure and pipeline are ready.
- When a client comes, the model is **retrained on their data quickly**.
- Position: *"We should be ready in a position where it's trainable. You can simply train it."*

**Testing and data protocol:**
- **Real (FCA-protected) data must never be used in testing.**
- The same **synthetic dataset** to be used across SIT, UAT, and model development.
- TSG will provide mathematical calculators/formulas (e.g., safeguarding calculations) as part of the story requirements — shifting testing left.
- Bala asked Chris to provide these calculators within story definitions going forward.

---

## 5. Architecture Review — Swathi's Feedback

Swathi led a technical review of the high-level architecture document previously shared.

### 5.1 Key Concern — Batch Processing vs. Kafka

**Question raised:** The architecture proposes Kafka for queuing. But many bank/EMI clients use **overnight batch processing** — transactions are processed in bulk at night, and reconciliation runs a few hours later. Which is the source of truth? How does Kafka handle this?

**SEQATO clarification:**
- Kafka is used **only for internal communication between microservices** — not for ingesting customer transaction data.
- Batch file ingestion (SFTP) is a **separate integration point** — not via Kafka.
- The two data flows are independent.

**Swathi's conclusion:** The current architecture does not document the customer data integration layer at all — this is a gap that needs to be addressed.

---

### 5.2 Architecture is Too Generic — Needs a Customisation Layer

**Swathi's assessment:** The current architecture is 70-80% generic components that will change based on each customer's environment. For example:
- Customers may use legacy systems that don't support microservices.
- Banks may have their own integration infrastructure.
- Deployment strategy (blue/green, canary, etc.) may not be supported.
- Estimated: **50-60% of proposed components may change per customer**.

**Proposed solution — Integration/Customisation Layer:**
Both Swathi and SEQATO agreed on the need for a **dedicated integration layer**:

- **Stable core layer:** Platform logic, compliance rules, AI models — constant across clients.
- **Customisation/integration layer:** Client-specific adapters, API connectors, data transforms — changes per deployment.
- A **questionnaire-based onboarding process** for new clients to capture their environment (data sources, existing systems, API capabilities) and configure the integration layer accordingly.

> *"If you have a layer dedicated for customisation, wherever changes are needed would be a layer where all those modules could be deployed. Wherever you think it's going to be stable and constant — that's a different layer. So only the changes have to happen on this integration layer."*

SEQATO acknowledged this was not in the original architecture design:

> *"Frankly speaking, in the first discussions I didn't get that kind of picture — I thought it would be a complete product given to the customer without any specific modifications."*

---

### 5.3 Low-Level Architecture Required

Swathi requested a **low-level architecture** alongside the high-level view, covering:
- Specific use cases (e.g., what happens if Kafka fails — dead letter queue strategy)
- AI model deployment scenarios (accuracy, retraining triggers, failure handling)
- Customer environment questionnaire → architecture output
- Security (deferred to a follow-up document/call)

**Action:** SEQATO to produce an updated, detailed architecture alongside the updated timeline.

---

## 6. Plan Assumptions and Risk Register

Bala flagged **inconsistency in the proposal**:
- There are **two risk registers and two assumptions sections** in the document — creating confusion.
- Some assumptions are now outdated (e.g., data availability questions have now been answered).
- The risk register must reflect current certainties vs. genuine open risks.

> *"The assumptions in the risk register is also an important weightage for us to do the final decision — we need to know what are the uncertainties."*

**Action:** Consolidate to a single risk register and single assumptions section. Remove resolved items. Ensure all remaining items are genuine open risks.

---

## 7. Governance — Change Management Board

Bala confirmed that once the project starts, any change to priorities will go through a **joint governance board**:

- **Membership:** TSG representatives + SEQATO representatives.
- **Purpose:** Evaluate any priority change request against business value vs. development disruption.
- **Decision criteria:** If a client requires a different module, the board assesses: Is the client value worth the disruption? (e.g., £1K/month client causing significant disruption = decline the change.)
- **Principle:** Development continuity is important — changes will be evaluated, not automatic.

---

## 8. Next Steps and Actions

| # | Action | Owner | By |
|---|--------|-------|----|
| 1 | Update delivery plan: SAF-2 → April, AUD-1 split into AUD-1/2/3/4, AI-3 + SAL-1 brought forward, Onboarding deprioritised | SEQATO (Robin/Sudip) | Same day (6 Apr) |
| 2 | Update detailed architecture: add integration/customisation layer, low-level components, customer questionnaire approach | SEQATO (Shyam/Rohit) | Same day — send with timeline |
| 3 | Bala to send written feedback via email | Bala (TSG) | 6 Apr |
| 4 | Consolidate risk register + assumptions to single section; remove resolved items | SEQATO | With updated plan |
| 5 | TSG to make final vendor decision | Bala (TSG) | **7 April 2026** |
| 6 | If selected: Vinita to lead contractual process in parallel with development start | Vinita (TSG) | Immediately after decision |
| 7 | Set up a further architecture deep-dive call with Swathi once updated architecture is shared | Both | After 7 Apr |
| 8 | Safeguarding specialist from global compliance partner to advise on feature fine-tuning | TSG | This week |

---

## 9. Key Decisions Made

| Decision | Detail |
|----------|--------|
| **Priority 1 April bundle: SAF-1+SAF-2, REC-1+REC-2, AUD-1+AUD-2** | These 6 items form the complete FCA PS25/12 compliance evidence bundle. Clients who buy safeguarding always buy reconciliation alongside. AUD-1+AUD-2 complete the FCA return and resolution pack. All must demo in April. |
| **SAF-1 + SAF-2 must demo on the same date — 30 April** | Functionally coupled — balance monitor is meaningless without reconciliation. Both run in parallel from 10 Apr by Stream A's 2 Java devs |
| **REC-1 + REC-2 included in Priority 1** | Reconciliation is inseparable from safeguarding as a sales unit — *"they want you to measure the safeguarding and reconciliation comes part of the measurement"* |
| **AUD-1 split into 5 sub-modules (AUD-1 to AUD-5)** | AUD-1 (Safeguarding Summary + FCA Auto-fill) + AUD-2 (Resolution Pack, config upload) demo **30 Apr**. AUD-3 (Recon + Transaction Monitoring) demo 19 Jun. AUD-4 (Merchant Risk Report) demo 26 Jun. AUD-5 (Breach & Incidents) demo 12 Jun |
| **Priority 2: AI-3 and SAL-1 brought forward** | USP for clients who already have compliance tools — differentiate via churn prediction and upsell analytics |
| **Priority 3: Governance** | GOV-1, GOV-2, GOV-3 — important but not the primary sales driver for the global compliance partner |
| **Priority 4 (last): Onboarding** | Crowded market; sales strategy is to enter via safeguarding/reconciliation and upsell onboarding 3-4 months after go-live |
| **Synthetic data only in testing** | Real FCA-protected data cannot be used in SIT or UAT |
| **Architecture needs a customisation/integration layer** | Separate from stable core — adapts per customer environment |
| **Vendor decision by 7 April** | Any delay loses development days against the FCA 7 May deadline |

---

## 10. Open Questions / Risks Identified in the Call

| Item | Detail |
|------|--------|
| **Can SAF-1 + SAF-2 truly be parallelised?** | Bala asserts yes (technically independent); SEQATO team to confirm |
| **AUD-1 April scope** | Exactly which FCA return fields are in AUD-1 vs. AUD-3 — needs BA story definition |
| **Integration layer questionnaire** | What questions determine a client's architecture needs — to be designed |
| **Security architecture** | Swathi has questions but deferred to follow-up document |
| **AI-3 timeline** | Bala felt the current timeline may be "too stretched" — review needed |
| **Global compliance partner requirements** | Safeguarding specialist joining this week — may add/change feature requirements |
