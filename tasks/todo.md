# TSG 360 EMI — Plan Update Tasks
## Source: Cross-Verification Report (2026-04-08)

---

## Todo Items

### 🔴 Critical Fixes

- [x] **1. Fix S0-1.1 RBAC task** — Updated description from "6 roles" → "8 roles", adding RECONCILIATION_OFFICER, AUDITOR, ML_ENGINEER, ACCOUNT_MANAGER to the Detailed Task List
- [x] **2. Add NOT-1 story (notification-svc)** — Added new story + 4 tasks to Detailed Task List (Kafka consumers, email/SMS dispatch, notification_log schema, HTML templates)
- [x] **3. Add NOT-1 to Delivery Plan** — Added to Story Points sheet (Stream B, Silver, 3 dev days, 5 SP, demo 22 May) and Delivery Plan sheet (row 34, Stream B section)
- [x] **4. Add THR-1 story (Threshold Settings UI)** — Added story + 4 tasks to Detailed Task List (11 params, audit-log, 4-eyes reset)
- [x] **5. Add THR-1 to Delivery Plan** — Added to Story Points (5 dev days, 8 SP, demo 16 Jul) and Delivery Plan sheet (row 20, after PS25-4)

### 🟠 Major Fixes

- [x] **6. Fix OB-1/2/3 service column** — Removed "kyc-adapter + aml-adapter" from service field (Task List rows 86-92 + Story Summary); now "onboarding-svc" only
- [x] **7. Fix intelligence-hub tier** — Already correct (Silver) in both plan files; noted in Delivery Plan notes column
- [x] **8. Fix AUD-4 dev start date** — Shifted 20 May → 03 Jun (after AI-2 demos 02 Jun); all downstream dates updated in Delivery Plan
- [x] **9. Add InsightFeed aggregate root to S0-4** — S0-4.2 task updated to reference 7 aggregate roots including InsightFeed (intelligence-hub bounded context)

### 🟡 Minor Fixes

- [x] **10. Standardise "Co-pilot" capitalisation** — "Co-Pilot" → "Co-pilot" in GOV-3 story name across all task rows (rows 96-100) and Story Summary
- [x] **11. Fix OB story ID in Story Points sheet** — "OB-1" → "OB-1/2/3" in Delivery Plan Story Points sheet

---

## Review

### Changes Made
- **Detailed Task List.xlsx**: 109 tasks total (was 101). 2 new stories added (NOT-1: 4 tasks, THR-1: 4 tasks). Story Summary updated to 25 stories / 275 SP. Demo Calendar Demo 5 updated to include NOT-1.
- **Project Delivery Plan.xlsx**: NOT-1 added to Delivery Plan (Stream B, 08 May dev start) and Story Points. THR-1 added after PS25-4 (row 20, 26 Jun dev start). AUD-4 dev start shifted 20 May → 03 Jun. OB story ID fixed. GOV-3 name standardised. Banners updated.
- Backups saved as `*_backup.xlsx` before any changes.

### Critical Risks Resolved
- **NOT-1 (PS25/12 risk)**: notification-svc now has a fully specified story and 4 tasks. Without this, the 90-second breach alert requirement (PS25/12 §15.2) could not be demonstrated.
- **RBAC (build risk)**: S0-1.1 now specifies all 8 roles required by the architecture doc's API table. Previously 4 roles were missing (RECONCILIATION_OFFICER, AUDITOR, ML_ENGINEER, ACCOUNT_MANAGER).
- **THR-1 (compliance audit risk)**: Threshold Settings UI now has a dedicated story. Without it, compliance officers had no UI to configure the 11 threshold parameters required under PS25/12.
