# Gap Analysis: Original Proposal vs Prototype Demo
**Document:** SEQATO Gap Analysis  
**Original Proposal Submitted:** 30 March 2026  
**Prototype Demo Date:** 2 April 2026  
**Prepared by:** SEQATO Software Solutions  
**Date:** 5 April 2026  

---

## Executive Summary

The original proposal (submitted 30 March 2026) was prepared before the detailed prototype walkthrough. Following the 2 April 2026 demo calls and meetings, a number of gaps, omissions, and insufficiencies have been identified. This document catalogues every gap so the revised proposal and delivery plan can address them completely.

Gaps are rated:
- **CRITICAL** — Directly impacts TSG's ability to evaluate the proposal or sell the product
- **HIGH** — Missing capability or detail that affects scope, pricing, or customer value
- **MEDIUM** — Incomplete or generic coverage that needs elaboration
- **LOW** — Minor omission or improvement opportunity

---

## Section 1: Project Plan Format (CRITICAL)

### Gap 1.1 — Plan not in TSG's required 13-column format (CRITICAL)
**What the proposal has:** A 3-row phase table with broad date ranges only (Phase 1: Apr 1–May 7, Phase 2: May 8–Jun 30, Phase 3: Jul 1–Sep 21).

**What TSG requires (stated explicitly in meeting):** A feature-by-feature breakdown with 13 columns per row:
1. Feature name
2. BA Story Start date
3. BA Story Completion date
4. TSG Sign-off (before dev begins)
5. Dev Start date
6. Dev Completion date
7. Integration Testing Start date
8. Integration Testing Completion date
9. TSG UAT Start date
10. TSG UAT Completion date
11. Promote to Demo Environment date
12. TSG Demo Environment Test date
13. NFT Start / Completion / TSG Verification date
14. VAPT Start / Completion / Issues date

**Impact:** TSG's technology team flagged this as insufficient. Cannot make a procurement decision without this level of detail.

### Gap 1.2 — Timeline extends to September; TSG wants 3 months (HIGH)
**What the proposal has:** Phase 3 completing 21 September 2026.

**What TSG wants:** All features delivered by end of June 2026 (3 months from April 1).

**Impact:** Proposal timeline is 3 months longer than TSG's expectation. Revised plan needed with June 30 hard target.

### Gap 1.3 — Priority order not reflected in plan (HIGH)
**What TSG stated in meeting:** Priority order is:
1. PS25/12 compliance features (12 modules) — generates ~£1,500/month
2. Remaining EMI Intel features — brings total to ~£4,000/month
3. EMI Onboarding — brings total to ~£8,000/month
4. EMI Sales — completes full platform

The plan must allow TSG to switch priorities mid-stream (e.g. if a client requests PS25/12 + Onboarding, the team must be able to reprioritise).

**Impact:** The original proposal has no feature-level priority ordering.

---

## Section 2: Missing Modules Entirely

### Gap 2.1 — Regulatory Change Scanner not mentioned (HIGH)
**What the prototype shows:** A dedicated module that auto-fetches FCA policy announcements, regulatory updates, and maps each change to affected internal controls. Shows "impact areas" and "suggested control updates."

**What the proposal has:** No mention of this module.

### Gap 2.2 — Threshold Settings / Configuration Panel not mentioned (HIGH)
**What the prototype shows:** A full configuration UI allowing EMI compliance staff to set and adjust thresholds including:
- Velocity limit: 15 transactions / 10 minutes
- FX tolerance: $0.05
- Circular flow detection: 6 hops
- Dormancy period: 90 days
- Unallocated funds aging: T+1, T+3, T+5 buckets
- All configurable per customer segment

**What the proposal has:** No mention of configurable thresholds or a settings panel.

### Gap 2.3 — Intelligence Hub as standalone dashboard with Smart Action Feed (MEDIUM)
**What the prototype shows:** A top-level "Intelligence Hub" dashboard that aggregates alerts, AI recommendations, and smart actions across all modules into one feed. Allows operators to act without drilling into individual modules.

**What the proposal has:** "Dashboard/reporting" mentioned generically — no dedicated Intelligence Hub concept or Smart Action Feed.

### Gap 2.4 — Scenario Lab / Forecast Simulator not mentioned (HIGH)
**What the prototype shows:** A 24-hour forward projection tool in the Safeguarding module allowing compliance staff to simulate different transaction volumes and see projected safeguarding coverage, with alerts if forecast breaches minimum threshold.

**What the proposal has:** No mention of this feature.

---

## Section 3: Insufficient Feature Detail

### Gap 3.1 — Safeguarding module detail insufficient (HIGH)
**What the proposal has:** "Safeguarding account management" and "reconciliation engine" mentioned.

**What the prototype shows:**
- Real-time safeguarding balance vs. e-money outstanding comparison
- T+1/T+3/T+5 aging buckets for unallocated funds
- Automatic breach detection with alert escalation
- Monthly FCA return pre-population
- Annual audit pack generation (PDF)
- Scenario Lab / 24hr forecast
- Blue-Green deployment with 60-second auto-rollback specifically for this module

**Missing from proposal:** Aging buckets, breach escalation workflow, automated FCA return pre-population, scenario lab, deployment strategy for this specific module.

### Gap 3.2 — Scheme Reconciliation detail insufficient (CRITICAL)
**What the proposal has:** "Reconciliation engine" in one sentence.

**What the prototype shows:**
- Batch file ingestion from BACS, Faster Payments, CHAPS, SEPA, Mastercard, Visa, Amex
- Suspense bucket management with aging
- Exception drill-down with manual override
- Reconciliation status dashboard with green/amber/red per scheme
- Output available by 06:00 UK time daily (SLA)
- Integration per scheme charged separately from licence fee
- "Reconciliation differences" document promised to be shared by TSG (mentioned in meeting)

**Missing from proposal:** Batch ingestion detail, per-scheme status, suspense management, exception workflow, 06:00 SLA commitment, integration pricing model.

### Gap 3.3 — Acknowledgement Letter Tracking not described (HIGH)
**What the prototype shows:** PS25/12 requires formal acknowledgement from the safeguarding bank. Module tracks: letter sent date, bank response received date, expiry date, renewal reminder. Shows compliance status as a traffic-light indicator.

**What the proposal has:** "FCA compliance reporting" mentioned — no acknowledgement letter workflow.

### Gap 3.4 — Governance Hub AI/NLP policy validation not described (HIGH)
**What the prototype shows:** Governance Hub uses NLP to:
- Parse internal policy documents
- Cross-reference against FCA Handbook and PS25/12 text
- Flag gaps and inconsistencies
- Generate suggested policy language
- Track version history with approval audit trail

**What the proposal has:** "Governance controls" mentioned generically. NLP policy analysis not described.

### Gap 3.5 — Wallet Detective graph visualisation and workflow missing (HIGH)
**What the proposal has:** "Transaction monitoring" and "ML anomaly detection."

**What the prototype shows:**
- Interactive network graph visualisation (nodes = wallets, edges = transactions)
- Three cluster type detections: Circular Flow, Micro-Split, High Velocity
- Cluster confidence score with SHAP feature attributions
- Workflow: Inspect → Freeze → Escalate (three-button action panel)
- RBAC: Freeze requires Supervisor role; Escalate creates AML case automatically
- Case reference number generated on escalation

**Missing from proposal:** Graph visualisation, cluster types, SHAP attributions, Inspect/Freeze/Escalate workflow, RBAC design for this feature.

### Gap 3.6 — Compliance Co-pilot AML workflow insufficient (HIGH)
**What the proposal has:** "AI-powered compliance assistance" in one line.

**What the prototype shows:**
- Auto-SAR (Suspicious Activity Report) generation with pre-filled NCA fields
- AML case management workflow with status tracking
- Regulatory references: MLR 2017, FCA FG24/1 explicitly
- Natural language query interface ("show me all transactions over £10,000 in the last 30 days")
- Evidence bundle assembly for submissions
- Audit trail of every AI recommendation accepted/rejected

**Missing from proposal:** SAR generation, AML case workflow, MLR 2017/FG24/1 references, evidence bundle, query interface.

### Gap 3.7 — AI Merchant Risk DNA component missing (HIGH)
**What the prototype shows:** Merchant risk scoring uses external signals including:
- Web presence scraping (domain age, SSL, reviews)
- Google Reviews sentiment analysis
- Companies House filing history (late filings, dissolved directors)
- Adverse media search results
- Combined into a "DNA" risk profile with SHAP breakdown

**What the proposal has:** "Merchant risk scoring" mentioned — no description of the external data sources or web intelligence component.

### Gap 3.8 — SHAP explainability treated as generic "explainable AI" (MEDIUM)
**What the proposal has:** "Explainable AI" mentioned as a design principle.

**What the prototype shows:** Every AI score in the platform — churn probability, merchant risk, AML cluster confidence, upsell conversion probability — displays a SHAP waterfall chart showing each feature's directional contribution and percentage. This is a core UX differentiator shown prominently in every module.

**Missing from proposal:** SHAP-specific methodology, feature attribution UI design, how it supports FCA accountability requirements (Article 22 GDPR / model transparency).

### Gap 3.9 — Customer Lifetime Value and Churn module (EMI Sales) not described (MEDIUM)
**What the proposal has:** "EMI Sales module" listed.

**What the prototype shows:**
- Customer portfolio view with Lifetime Value (LTV) metric
- Churn probability score per customer (ML model)
- Monthly revenue contribution
- Historical activity: logins, transaction volume trend (Oct–Mar)
- AI-generated retention action recommendations with projected revenue uplift (e.g. "5% retention improvement → £X")
- Launch Campaign button triggers configurable downstream workflow

**Missing from proposal:** LTV calculation, churn ML model, revenue-per-action projection, campaign launch workflow.

### Gap 3.10 — Upselling / Cross-sell personalisation not described (MEDIUM)
**What the prototype shows:**
- Identifies cross-sell opportunities per merchant (e.g. FX hedging, multi-currency accounts)
- Shows conversion probability estimate
- Shows projected revenue from conversion
- "Launch Campaign" sends tailored message to merchant

**What the proposal has:** No mention of cross-sell/upsell personalisation engine.

---

## Section 4: EMI Onboarding Gaps

### Gap 4.1 — 8-step onboarding wizard not described (HIGH)
**What the prototype shows:** A guided 8-step wizard:
1. Company Details
2. Director Information
3. Beneficial Owners (UBOs)
4. Business Activity
5. Expected Transaction Volumes
6. Document Upload
7. Automated Checks (13 checks run in parallel)
8. Review & Submit

**What the proposal has:** "KYC/KYB onboarding" mentioned — no wizard steps, no UBO collection, no document upload flow.

### Gap 4.2 — 13 automated onboarding checks not all listed (HIGH)
**What the proposal mentions:** Partial list (Companies House, sanctions, PEP).

**What the prototype shows (full list of 13 checks):**
1. Companies House verification
2. Director identity verification (passport/driving licence OCR)
3. PEP (Politically Exposed Person) screening
4. Sanctions list check (OFAC, HMT, UN)
5. Adverse media search
6. HMRC VAT registration verification
7. Website verification (domain ownership, SSL, live status)
8. Blacklist check (internal EMI blacklist + shared fraud database)
9. Regulatory Action History (FCA register cross-reference)
10. UBO verification (each beneficial owner >25%)
11. AML risk scoring
12. Transaction volume plausibility check
13. Geographic risk assessment

**Missing from proposal:** 8 of 13 checks not mentioned. OTP verification for applicant identity also not mentioned.

### Gap 4.3 — Risk Journey / Dynamic questioning not mentioned (MEDIUM)
**What the prototype shows:** Based on answers, the onboarding form dynamically adds or removes questions. High-risk business types trigger additional "Risk Journey" questions about fund sources, expected transaction corridors, and third-party payment arrangements.

**What the proposal has:** No mention of dynamic/risk-adaptive questioning.

### Gap 4.4 — Onboarding app on separate domain (fragmentation risk) (MEDIUM)
**What the prototype shows:** The onboarding portal appears to be hosted on a separate subdomain from the main platform. This creates a potential UX fragmentation issue noted during demo.

**What the proposal has:** No mention of deployment architecture for onboarding vs. core platform.

### Gap 4.5 — Third-party vendor fees not addressed (HIGH)
**What the meeting confirmed:** KYC/AML/adverse media vendor fees (e.g. Experian, ComplyAdvantage, Refinitiv) are paid **directly by the EMI client** and are **not included in the SEQATO licence fee**. Scheme integration fees are also separate.

**What the proposal has:** No mention of this commercial model. Could cause confusion or pricing disputes.

---

## Section 5: Commercial and Pricing Gaps

### Gap 5.1 — Revenue tiers not mentioned (HIGH)
**What the meeting confirmed:**
- PS25/12 only → ~£1,500/month per EMI client
- Full EMI Intel → ~£4,000/month
- EMI Intel + Onboarding → ~£8,000/month
- Full platform (+ Sales) → higher tier

**What the proposal has:** Pricing tiers listed as Silver £81K/yr, Gold £162K/yr, Platinum £324K/yr — but these are annual figures. The monthly per-EMI-client breakdown that TSG uses for sales conversations is not present.

### Gap 5.2 — Integration pricing model not described (HIGH)
**What the meeting confirmed:** Each payment scheme integration (BACS, FPS, Mastercard, etc.) is priced separately on top of the licence fee.

**What the proposal has:** No mention of integration pricing.

### Gap 5.3 — Target market size not referenced (LOW)
**What the meeting confirmed:** TSG's immediate target is 200+ UK EMIs, then GCC (Gulf Cooperation Council) EMIs after regulation passes.

**What the proposal has:** No market sizing or target customer count referenced.

---

## Section 6: Technical and Architecture Gaps

### Gap 6.1 — RBAC role definitions not specified (HIGH)
**What the proposal has:** "RBAC" mentioned as a security control.

**What is needed (evidenced from prototype):**
- Operator / Analyst / Supervisor / Admin role hierarchy
- Freeze action requires Supervisor or above
- Escalate to AML case requires Compliance Officer role
- Audit log access restricted to Compliance Manager+
- Threshold Settings changes require Admin approval workflow

**Missing from proposal:** No role definitions, no permission matrix, no approval workflow design for sensitive actions.

### Gap 6.2 — Mixpanel analytics integration not mentioned (LOW)
**What the prototype shows:** Mixpanel analytics SDK embedded in the React frontend for user behaviour tracking and feature usage analytics.

**What the proposal has:** No mention.

### Gap 6.3 — Real-time data refresh architecture not described (MEDIUM)
**What the prototype shows:** Dashboards show "last refreshed X minutes ago" with auto-refresh. Some panels use WebSocket/SSE for near-real-time updates.

**What the proposal has:** Generic "real-time monitoring" — no description of WebSocket/SSE architecture or refresh cadence.

### Gap 6.4 — Frontend tech stack partially correct but missing detail (LOW)
**What the prototype confirms:** React 18 + Vite + Radix UI + i18next (en-GB locale) + Mixpanel.

**What the proposal has:** React 18/TypeScript — correct but Vite, Radix UI, and i18next not mentioned.

### Gap 6.5 — Integration architecture: batch files not APIs (MEDIUM)
**What the meeting confirmed:** Scheme data arrives via batch files (SFTP/file drop), not real-time APIs. The reconciliation engine processes these overnight/morning batches to meet the 06:00 output SLA.

**What the proposal has:** "API integrations" mentioned generally — could imply real-time APIs, which is incorrect for scheme data.

---

## Section 7: Non-Functional Requirement Gaps

### Gap 7.1 — NFT evidence required by TSG for FCA submission (CRITICAL)
**What TSG stated in meeting:** NFT (Non-Functional Testing) evidence must be formally verified by TSG and may be submitted to the FCA as a compliance certificate. Each NFT item needs: start date, completion date, TSG verification date.

**What the proposal has:** NFR section lists 7 dimensions (availability, performance, etc.) but no NFT evidence plan or verification process.

### Gap 7.2 — VAPT schedule not planned (HIGH)
**What TSG stated in meeting:** VAPT (Vulnerability Assessment and Penetration Testing) start date, completion date, and issues list must be included in the plan.

**What the proposal has:** Security section mentions penetration testing as a commitment — no scheduled dates.

### Gap 7.3 — 06:00 UK time reconciliation SLA not formalised (MEDIUM)
**What was confirmed:** Reconciliation output available by 06:00 UK time daily.

**What the proposal has:** "High availability" mentioned — 06:00 SLA not explicitly stated as a measurable NFR.

---

## Section 8: Process and Governance Gaps

### Gap 8.1 — TSG sign-off gate before development not planned (HIGH)
**What TSG requested:** For each feature, BA story must be signed off by TSG before development begins. This is a formal gate in the plan.

**What the proposal has:** No mention of TSG sign-off gates in the development process.

### Gap 8.2 — Demo environment promotion step not planned (MEDIUM)
**What TSG requested:** After integration testing and TSG UAT, each feature must be promoted to a demo environment where TSG performs a final demo test.

**What the proposal has:** "UAT" mentioned — no separate demo environment promotion step.

---

## Summary of Gaps by Criticality

| Priority | Gap ID | Description |
|----------|--------|-------------|
| CRITICAL | 1.1 | Plan not in TSG's 13-column format |
| CRITICAL | 3.2 | Scheme Reconciliation detail insufficient |
| CRITICAL | 7.1 | NFT evidence plan missing |
| HIGH | 1.2 | Timeline 3 months longer than TSG expects |
| HIGH | 1.3 | Priority order not reflected |
| HIGH | 2.1 | Regulatory Change Scanner missing |
| HIGH | 2.2 | Threshold Settings / Config panel missing |
| HIGH | 2.4 | Scenario Lab / Forecast Simulator missing |
| HIGH | 3.1 | Safeguarding aging buckets / scenario lab missing |
| HIGH | 3.3 | Acknowledgement letter tracking missing |
| HIGH | 3.4 | Governance Hub NLP policy validation missing |
| HIGH | 3.5 | Wallet Detective graph + workflow missing |
| HIGH | 3.6 | Compliance Co-pilot SAR/AML workflow missing |
| HIGH | 3.7 | Merchant Risk DNA external signals missing |
| HIGH | 4.1 | Onboarding 8-step wizard not described |
| HIGH | 4.2 | 8 of 13 automated checks not listed |
| HIGH | 4.5 | Third-party vendor fee model not addressed |
| HIGH | 5.1 | Monthly revenue tiers not stated |
| HIGH | 5.2 | Integration pricing model missing |
| HIGH | 6.1 | RBAC role definitions missing |
| HIGH | 7.2 | VAPT schedule not planned |
| HIGH | 8.1 | TSG sign-off gate not planned |
| MEDIUM | 2.3 | Intelligence Hub / Smart Action Feed missing |
| MEDIUM | 3.8 | SHAP methodology not specified |
| MEDIUM | 3.9 | EMI Sales churn model not described |
| MEDIUM | 3.10 | Cross-sell personalisation not described |
| MEDIUM | 4.3 | Risk Journey / dynamic questioning missing |
| MEDIUM | 4.4 | Onboarding separate domain risk not addressed |
| MEDIUM | 6.3 | Real-time refresh architecture not described |
| MEDIUM | 6.5 | Batch file vs API integration not clarified |
| MEDIUM | 7.3 | 06:00 reconciliation SLA not formalised |
| MEDIUM | 8.2 | Demo environment promotion step not planned |
| LOW | 5.3 | Target market size not referenced |
| LOW | 6.2 | Mixpanel analytics not mentioned |
| LOW | 6.4 | Frontend stack detail (Vite/Radix/i18next) |

---

## Recommended Actions for Revised Proposal

1. **Replace the 3-row phase table** with the full 13-column feature-by-feature plan (Excel format)
2. **Compress timeline to June 30, 2026** with prioritisation: PS25/12 → Full EMI Intel → Onboarding → Sales
3. **Add module descriptions** for Regulatory Change Scanner, Threshold Settings, Scenario Lab, Intelligence Hub
4. **Expand all feature descriptions** with the prototype-specific detail (wizards, workflows, SHAP charts, graph viz)
5. **Update onboarding section** with full 8-step wizard and all 13 automated checks
6. **Add commercial clarity** on integration pricing model and third-party vendor fee pass-through
7. **Define RBAC roles** with permission matrix for sensitive actions
8. **Add NFT evidence plan** with TSG verification dates
9. **Schedule VAPT** with start/completion/issues columns
10. **Add TSG sign-off gates** before each development phase starts
