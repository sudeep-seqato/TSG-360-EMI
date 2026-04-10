"""
Generates TSG 360 EMI - Detailed Task List.xlsx
Each story is broken into individual granular sub-tasks, one row per task.
"""
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ── Colours ───────────────────────────────────────────────────────────────────
NAVY       = "1A3A5C"
BLUE       = "1E6AC2"
GREEN      = "2F9E44"
ORANGE     = "E8590C"
RED        = "C92A2A"
PURPLE     = "7048E8"
GOLD_COL   = "E9A100"
WHITE      = "FFFFFF"
LIGHT_BLUE = "F0F4FA"
LIGHT_GREEN= "E6F4EA"
LIGHT_RED  = "FFF0F0"
LIGHT_AMB  = "FFF8E1"
GREY_MID   = "607D8B"

def fill(hex_colour):
    return PatternFill("solid", fgColor=hex_colour)

def fnt(bold=False, color="000000", size=9, italic=False):
    return Font(bold=bold, color=color, size=size, italic=italic)

def aln(wrap=True, h="left", v="center"):
    return Alignment(wrap_text=wrap, horizontal=h, vertical=v)

def bdr(color="BBCCE0"):
    s = Side(style="thin", color=color)
    return Border(left=s, right=s, top=s, bottom=s)

# ── Priority / Tier colour maps ───────────────────────────────────────────────
PRIORITY_FILL = {
    "Sprint 0":              ("4A4A6A", WHITE),
    "P1 — PS25/12":          (BLUE,    WHITE),
    "P2 — EMI Intelligence": (PURPLE,  WHITE),
    "P3 — Governance":       (GOLD_COL,WHITE),
    "P4 — Onboarding":       (GREEN,   WHITE),
    "Remaining":             (GREY_MID,WHITE),
}
TIER_FILL = {
    "Silver":    ("5C6BC0", WHITE),
    "Gold":      (GOLD_COL, WHITE),
    "Platinum":  (PURPLE,   WHITE),
    "All Tiers": (GREY_MID, WHITE),
}
CAT_FILL = {
    "Backend":        ("1565C0", WHITE),
    "Frontend":       ("00838F", WHITE),
    "Database":       ("283593", WHITE),
    "AI/ML":          (PURPLE,   WHITE),
    "Infrastructure": (GREY_MID, WHITE),
    "Integration":    ("00695C", WHITE),
    "Security":       (RED,      WHITE),
    "Testing":        (GREEN,    WHITE),
}

# ══════════════════════════════════════════════════════════════════════════════
# GRANULAR TASK DATA — one entry per individual task
# Format: (story_id, story_name, priority, stream, tier, service, owner,
#          demo_date, task_num, task_name, category, description, est_days, status)
# ══════════════════════════════════════════════════════════════════════════════
TASKS = [

    # ────────────────────────────────────────────────────────────────────────
    # SPRINT 0 — FOUNDATION
    # ────────────────────────────────────────────────────────────────────────
    ("S0-1","RBAC / Keycloak Identity Framework","Sprint 0","All Streams","All Tiers","keycloak + kong","Dev Lead + DevOps","N/A",
     1,"Configure Keycloak realm and 6 RBAC roles","Infrastructure",
     "Set up Keycloak realm for TSG 360 EMI. Create 6 roles: SUPER_ADMIN, COMPLIANCE_OFFICER (MFA mandatory), ONBOARDING_OFFICER, OPERATIONS, READ_ONLY, SYSTEM_SERVICE.","0.5","Not Started"),

    ("S0-1","RBAC / Keycloak Identity Framework","Sprint 0","All Streams","All Tiers","keycloak + kong","Dev Lead + DevOps","N/A",
     2,"Configure JWT RS256 tokens and TTLs","Infrastructure",
     "Set JWT RS256 signing key. Configure 15-minute TTL for user tokens, 5-minute TTL for service account tokens (aud=internal). Enable refresh token rotation.","0.5","Not Started"),

    ("S0-1","RBAC / Keycloak Identity Framework","Sprint 0","All Streams","All Tiers","keycloak + kong","Dev Lead + DevOps","N/A",
     3,"Integrate Kong API Gateway with Keycloak JWT validation","Infrastructure",
     "Configure Kong JWT plugin to validate RS256 tokens on every request. Set up tier enforcement: return 403 TIER_UPGRADE_REQUIRED if Silver token calls Gold/Platinum endpoint. Add IP allowlisting plugin.","0.5","Not Started"),

    ("S0-1","RBAC / Keycloak Identity Framework","Sprint 0","All Streams","All Tiers","keycloak + kong","Dev Lead + DevOps","N/A",
     4,"Implement 4-eyes approval flow enforcement in use case layer","Backend",
     "Enforce submitter ≠ approver rule in Spring Security use case interceptor. Any approval action (wallet freeze, onboarding decision, SAR submission) must be performed by a different user than the submitter. Write unit tests for boundary cases.","0.5","Not Started"),

    ("S0-2","SHAP Attribution Library & Schema","Sprint 0","All Streams","All Tiers","shared library","Python Dev 1","N/A",
     1,"Implement SHAPExplainerPort outbound port interface","AI/ML",
     "Define SHAPExplainerPort as a Python abstract base class (ABC). All AI services implement this port. Input: model output + feature vector. Output: dict of {feature_name: shap_value} plus a top-5 ranked list.","0.5","Not Started"),

    ("S0-2","SHAP Attribution Library & Schema","Sprint 0","All Streams","All Tiers","shared library","Python Dev 1","N/A",
     2,"Build shared SHAP waterfall React component","Frontend",
     "Create reusable <SHAPWaterfall /> React component. Props: feature_importances (dict), title (string), threshold (number). Renders horizontal bar chart with positive (blue) and negative (red) contributions. Storybook story included.","0.5","Not Started"),

    ("S0-2","SHAP Attribution Library & Schema","Sprint 0","All Streams","All Tiers","shared library","Python Dev 1","N/A",
     3,"Define SHAP feature importance schema in audit_log","Database",
     "Add shap_explanation JSONB column to audit_log. Schema: {model_id, model_version, prediction, features: [{name, value, shap_value}], top_5: [string]}. Store with every AI model prediction for 7-year FCA retention.","0.5","Not Started"),

    ("S0-3","Apache Camel Inbound Adapter Framework","Sprint 0","All Streams","Silver","camel-adapters","Java Dev 3","N/A",
     1,"Implement SFTP Batch adapter route","Integration",
     "Apache Camel SFTP route: poll client SFTP every 60 minutes. On file arrival: compute SHA-256 hash, check batch_file_lock table (idempotency), reject duplicate. Parse file, validate schema (fail-fast with quarantine bucket). Normalise to canonical Transaction model, publish to batch.received Kafka topic.","0.5","Not Started"),

    ("S0-3","Apache Camel Inbound Adapter Framework","Sprint 0","All Streams","Silver","camel-adapters","Java Dev 3","N/A",
     2,"Implement REST/Webhook adapter route","Integration",
     "Camel REST adapter: accept POST /inbound/transactions from client webhook. Validate Idempotency-Key header (reject duplicate within 24h window). Synchronous ACK (<50ms). Normalise payload → canonical Transaction → batch.received Kafka.","0.5","Not Started"),

    ("S0-3","Apache Camel Inbound Adapter Framework","Sprint 0","All Streams","Silver","camel-adapters","Java Dev 3","N/A",
     3,"Implement JDBC Legacy adapter route","Integration",
     "Camel JDBC adapter: connect to client legacy DB. Run delta query on last_modified timestamp column. Stream results in batches of 1,000 rows. Normalise each row to canonical Transaction model → batch.received Kafka. Track last-processed timestamp in adapter state table.","0.5","Not Started"),

    ("S0-3","Apache Camel Inbound Adapter Framework","Sprint 0","All Streams","Silver","camel-adapters","Java Dev 3","N/A",
     4,"Implement MQ (ActiveMQ/IBM MQ) adapter route","Integration",
     "Camel JMS adapter: connect to client ActiveMQ or IBM MQ broker. Consume messages, acknowledge after successful normalisation. On parse failure: move to quarantine topic, raise alert. Normalise → canonical Transaction → batch.received Kafka.","0.5","Not Started"),

    ("S0-4","Hexagonal Domain Skeleton & PostgreSQL Schema Bootstrap","Sprint 0","All Streams","All Tiers","all services","Java Dev 1 + Dev Lead","N/A",
     1,"Create Maven multi-module hexagonal project structure","Backend",
     "Set up Maven parent POM with modules: domain/, application/, adapter-in/, adapter-out/, infrastructure/. Enforce no Spring/JPA imports in domain/. Add ArchUnit test to fail build if domain layer imports infrastructure classes.","0.5","Not Started"),

    ("S0-4","Hexagonal Domain Skeleton & PostgreSQL Schema Bootstrap","Sprint 0","All Streams","All Tiers","all services","Java Dev 1 + Dev Lead","N/A",
     2,"Define 6 aggregate roots with invariant enforcement","Backend",
     "Create SafeguardingAccount, ReconciliationRun, OnboardingApplication, Wallet, MerchantProfile, ComplianceCase aggregate root classes in domain/. Each aggregate enforces its own invariants (e.g., SafeguardingAccount: balance must never go negative; ComplianceCase: SAR status is immutable once submitted).","0.5","Not Started"),

    ("S0-4","Hexagonal Domain Skeleton & PostgreSQL Schema Bootstrap","Sprint 0","All Tiers","All Tiers","all services","Java Dev 1 + Dev Lead","N/A",
     3,"Define value objects: Money, RiskScore, CoverageRatio","Backend",
     "Implement immutable value objects. Money: BigDecimal + ISO 4217 currency, add(), subtract(), isNegative() — never raw double/float. RiskScore: int 0–100, validated at construction, band() returns LOW/MEDIUM/HIGH. CoverageRatio: BigDecimal 0.00–1.00+, isBelowThreshold(). All value objects: equals() by value, no ID.","0.5","Not Started"),

    ("S0-4","Hexagonal Domain Skeleton & PostgreSQL Schema Bootstrap","Sprint 0","All Tiers","All Tiers","all services","Java Dev 1 + Dev Lead","N/A",
     4,"Flyway V1 migration: all Silver tier schemas","Database",
     "Create Flyway V1__initial_schema.sql. Schemas: safeguarding (safeguarding_accounts, coverage_snapshots, forecast_cache), reconciliation (batch_file_lock, reconciliation_runs, transactions), audit (audit_log INSERT-ONLY, fca_returns, resolution_packs), governance (insurance_policies, policies_procedures). Run in CI — must complete clean with zero errors.","0.5","Not Started"),

    ("S0-4","Hexagonal Domain Skeleton & PostgreSQL Schema Bootstrap","Sprint 0","All Tiers","All Tiers","all services","Java Dev 1 + Dev Lead","N/A",
     5,"Enforce audit_log as INSERT-ONLY with SHA-256 hash chain","Database",
     "Create PostgreSQL trigger on audit_log that raises exception on UPDATE or DELETE (FCA requirement — immutable audit trail). Add sha256_hash column: each row's hash = SHA-256(previous_hash + row_content). Implement HashChainValidatorPort to verify chain integrity. Add RLS policy: only audit-svc service account can INSERT.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # SAF-2
    # ────────────────────────────────────────────────────────────────────────
    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     1,"Implement ReconciliationRun aggregate with state machine","Backend",
     "Define ReconciliationRun aggregate root in domain/. States: OPEN → RUNNING → CLOSED (success) or EXCEPTION. Invariant: cannot close a run with unresolved CRITICAL exceptions. Methods: start(), matchTransaction(), raiseException(), close(). All state transitions written to audit_log.","1","Not Started"),

    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     2,"SHA-256 batch file idempotency lock","Backend",
     "Implement BatchFileLockPort (outbound). On receipt of batch: compute SHA-256 of file content, check batch_file_lock table for (batch_date, file_hash) unique index. If duplicate: reject with 409 Conflict, log to audit_log. Guarantees exactly-once batch processing even under retry.","0.5","Not Started"),

    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     3,"Internal reconciliation: EMI ledger vs safeguarding account","Backend",
     "MatchTransactionUseCase: for each transaction in batch, match EMI internal ledger balance against safeguarding account balance. Classify matched vs unmatched vs partially matched. Compute daily coverage ratio. Write ReconciliationRun result to reconciliation_runs table.","1.5","Not Started"),

    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     4,"External reconciliation: bank statement vs EMI ledger","Backend",
     "Extend MatchTransactionUseCase for external recon: parse bank statement (SFTP file via S0-3 adapter), match each bank entry against EMI ledger. Detect shortfall (bank < EMI expectation) and excess (bank > EMI expectation). Compute daily reconciliation variance.","1.5","Not Started"),

    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     5,"Same-day shortfall/excess detection and approval workflow","Backend",
     "On shortfall detected: raise ReconciliationException (CRITICAL), publish safeguarding.shortfall.detected Kafka event, trigger 4-eyes approval workflow for excess release (COMPLIANCE_OFFICER + FINANCE_MANAGER approval required). SLA: shortfall alert visible on dashboard within 30 seconds.","1","Not Started"),

    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     6,"Outbox pattern: DB write then Kafka publish","Backend",
     "Implement TransactionalOutboxPublisher: write to reconciliation_outbox table in same DB transaction as ReconciliationRun update. Separate relay thread polls outbox, publishes to reconciliation.completed Kafka topic, marks as published. 3 retries with 1s/2s/4s backoff → DLQ on failure. Guarantees no message loss.","1","Not Started"),

    ("SAF-2","Safeguarding Reconciliation Engine (Internal + External)","P1 — PS25/12","Stream A-2","Silver","reconciliation-svc","Java Dev 2","29 Apr 2026",
     7,"Integration test: end-to-end batch → reconciliation → event","Testing",
     "Write integration test (Testcontainers: PostgreSQL + Kafka): submit SFTP batch → verify ReconciliationRun state transitions → verify reconciliation.completed on Kafka topic → verify audit_log entry → verify duplicate batch rejected. CI must pass this test on every PR.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # REC-1
    # ────────────────────────────────────────────────────────────────────────
    ("REC-1","Scheme Reconciliation — BACS & Faster Payments","P1 — PS25/12","Stream B","Silver","reconciliation-svc","Java Dev 3","29 Apr 2026",
     1,"BACS file parser and normaliser","Integration",
     "Implement BACS Standard 18 file parser as a Camel processor plugin into S0-3 framework. Parse header, detail, trailer records. Normalise to canonical Transaction model: transaction_id, type (WALLET_IN/WALLET_OUT/WALLET_TO_WALLET), amount (Money), scheme=BACS, value_date, reference. Validate mandatory fields — quarantine on parse error.","1","Not Started"),

    ("REC-1","Scheme Reconciliation — BACS & Faster Payments","P1 — PS25/12","Stream B","Silver","reconciliation-svc","Java Dev 3","29 Apr 2026",
     2,"Faster Payments (ISO 20022) file parser and normaliser","Integration",
     "Implement FPS ISO 20022 XML parser as a Camel processor. Parse pacs.008 and pacs.002 messages. Normalise to canonical Transaction model with scheme=FPS. Validate BIC/IBAN format. Map FPS status codes to internal status enum (SETTLED, RETURNED, PENDING).","1","Not Started"),

    ("REC-1","Scheme Reconciliation — BACS & Faster Payments","P1 — PS25/12","Stream B","Silver","reconciliation-svc","Java Dev 3","29 Apr 2026",
     3,"Auto-match engine: ≥99.5% confidence threshold","Backend",
     "Implement MatchTransactionUseCase matching logic: match scheme file transactions against internal EMI ledger by (amount, value_date, reference, scheme). Confidence scoring: exact match = 1.0, amount+date match = 0.97, amount-only = 0.80. Accept match at ≥0.995 confidence. Below threshold → unmatched queue.","1.5","Not Started"),

    ("REC-1","Scheme Reconciliation — BACS & Faster Payments","P1 — PS25/12","Stream B","Silver","reconciliation-svc","Java Dev 3","29 Apr 2026",
     4,"Unmatched item queue and FX variance tolerance","Backend",
     "Route unmatched transactions to unmatched_items table with status=PENDING_REVIEW. UI displays unmatched queue with aging (hours since receipt). Apply configurable FX variance tolerance: transactions within ±0.5% of expected amount after FX conversion are auto-matched with reduced confidence.","1","Not Started"),

    ("REC-1","Scheme Reconciliation — BACS & Faster Payments","P1 — PS25/12","Stream B","Silver","reconciliation-svc","Java Dev 3","29 Apr 2026",
     5,"Integration test: BACS/FPS batch reconciliation pipeline","Testing",
     "Integration test (Testcontainers): submit 10,000-row BACS test file → verify ≥99.5% auto-match rate → verify unmatched items in queue → verify reconciliation.completed Kafka event → verify audit_log. Include FX variance test case.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # SAF-1
    # ────────────────────────────────────────────────────────────────────────
    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     1,"SafeguardingAccount aggregate: balance monitor and coverage ratio","Backend",
     "Implement SafeguardingAccount aggregate root. CalculateCoverageUseCase: coverage_ratio = safeguarding_balance / total_emoney_outstanding. Invariant: balance must never go negative. On every balance change: recompute coverage_ratio, write CoverageSnapshot to coverage_snapshots table, cache in Redis (ForecastCachePort, TTL 5min).","1","Not Started"),

    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     2,"ARIMA time-series breach predictor (Python FastAPI sidecar)","AI/ML",
     "Python FastAPI sidecar on port 8001. POST /predict: accepts 90-day coverage_ratio history. Fits ARIMA(p,d,q) model (auto-selected via pmdarima). Forecasts next 24 hours hourly. Returns: {forecast: [{hour, predicted_coverage}], breach_probability, horizon_hours, shap_values}. Model stored in /models/ directory, retrained nightly.","1.5","Not Started"),

    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     3,"Monte Carlo simulation for breach confidence interval","AI/ML",
     "Add Monte Carlo simulation to Python sidecar: run 1,000 simulations with volatility sampled from historical data. Compute 5th/95th percentile coverage bands. Include in forecast response as confidence_interval: {p5, p95} per hour. Used in Scenario Lab (PS25-4).","1","Not Started"),

    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     4,"SHAP explanation per forecast hour","AI/ML",
     "Compute SHAP TreeExplainer values for each hourly prediction. Top contributing features: recent_balance_trend, day_of_week, month_end_proximity, scheme_settlement_lag, fx_movement. Return shap_values dict via SHAPExplainerPort. Store in audit_log JSONB column.","0.5","Not Started"),

    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     5,"Redis forecast cache (ForecastCachePort) and configurable thresholds","Backend",
     "ForecastCachePort: store forecast JSON in Redis with key=firm_id, TTL=5min. On cache miss: call Python sidecar. Threshold config: SAFE ≥ 105%, EARLY_WARNING ≤ 103%, HARD_BREACH < 100%. Thresholds configurable per firm in governance-svc (links to PS25-4). On threshold breach: publish safeguarding.breach.predicted Kafka event.","1","Not Started"),

    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     6,"FX-denominated safeguarding: prior business day spot rate","Backend",
     "FxRateProviderPort (outbound, circuit-breaker wrapped): fetch prior business day spot rate for each non-GBP safeguarding balance currency. Convert to GBP for coverage calculation. On FX provider outage: use last-known rate (staleness flag set), log to SIEM, alert COMPLIANCE_OFFICER.","1","Not Started"),

    ("SAF-1","Safeguarding Balance Monitor + Breach Predictor","P1 — PS25/12","Stream A-1","Silver","safeguarding-svc","Java Dev 1 + Python Dev 1","30 Apr 2026",
     7,"WebSocket breach alert to Compliance Dashboard","Frontend",
     "Spring WebSocket endpoint: push safeguarding.breach.predicted events to connected dashboard clients in real time. React dashboard subscribes on page load (useWebSocket hook). On breach event: display red alert banner with breach probability, hours until breach, SHAP top factors. Alert persists until coverage restored.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AUD-2
    # ────────────────────────────────────────────────────────────────────────
    ("AUD-2","Resolution Pack Generator (Config / Data Upload)","P1 — PS25/12","Stream A-2","Silver","audit-svc","Java Dev 2","30 Apr 2026",
     1,"Trust account holders configuration UI","Frontend",
     "Build configuration form: add/edit/remove safeguarding trust account holders (bank name, account number, account type, currency, balance). Data stored in governance schema. No real-time dependency — config-only. Validate: at least one Type A or Type B account must be configured before FCA return can be generated.","0.5","Not Started"),

    ("AUD-2","Resolution Pack Generator (Config / Data Upload)","P1 — PS25/12","Stream A-2","Silver","audit-svc","Java Dev 2","30 Apr 2026",
     2,"Jinja2 PDF template for FCA acknowledgement letters","Backend",
     "Implement PdfGeneratorPort using Jinja2 + WeasyPrint. Template: FCA acknowledgement letter with fields: firm_name, reference_number, reporting_period, contact_name, date. Template stored in /templates/fca_acknowledgement.html. Generate PDF from data, store in MinIO, return download URL.","0.5","Not Started"),

    ("AUD-2","Resolution Pack Generator (Config / Data Upload)","P1 — PS25/12","Stream A-2","Silver","audit-svc","Java Dev 2","30 Apr 2026",
     3,"Resolution pack ZIP bundler","Backend",
     "ResolutionPackPort: on user trigger, bundle: (1) audit_log extract for reporting period as CSV, (2) reconciliation_runs summary PDF, (3) coverage_snapshots history chart PNG, (4) acknowledgement letter PDF, (5) trust account holders config export. Bundle into ZIP, store in MinIO with 7-year retention tag, return signed download URL.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # SAL-1
    # ────────────────────────────────────────────────────────────────────────
    ("SAL-1","Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics","P2 — EMI Intelligence","Stream E","Platinum","sales-engine","React Dev + Node Dev","30 Apr 2026",
     1,"Revenue Opportunities UI — upsell/cross-sell dashboard","Frontend",
     "Build Revenue Opportunities tab. Display tier upgrade recommendations (Silver → Gold → Platinum) with estimated revenue uplift. Show collaborative filtering recommendations per customer: top 3 upsell products ranked by propensity score. Cold-start uses synthetic data until AI-3 model is live.","1.5","Not Started"),

    ("SAL-1","Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics","P2 — EMI Intelligence","Stream E","Platinum","sales-engine","React Dev + Node Dev","30 Apr 2026",
     2,"Campaign Launch workflow","Frontend",
     "Build Campaign Launch wizard: (1) select target segment (by tier/risk/churn score), (2) choose upsell offer template, (3) set campaign dates and budget, (4) preview and confirm. Campaign stored in campaigns table. On launch: UpsellRecommendationUseCase routes offers to sales team alert feed.","1","Not Started"),

    ("SAL-1","Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics","P2 — EMI Intelligence","Stream E","Platinum","sales-engine","React Dev + Node Dev","30 Apr 2026",
     3,"Sales Analytics Dashboard","Frontend",
     "Build Sales Analytics Dashboard: MRR trend chart, active campaigns table, conversion funnel (prospect → engaged → converted), churn risk heatmap by segment. Data refreshed every 5 minutes from Redis read-model. Export to CSV/PDF.","1","Not Started"),

    ("SAL-1","Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics","P2 — EMI Intelligence","Stream E","Platinum","sales-engine","React Dev + Node Dev","30 Apr 2026",
     4,"Collaborative filtering recommendation engine (Phase 1a — synthetic data)","AI/ML",
     "Implement UpsellRecommendationUseCase: item-based collaborative filtering using synthetic customer-product interaction matrix (generated from FCA tier definitions). Compute cosine similarity. Top-3 recommendations per customer. Phase 1b: replace synthetic with AI-3 churn predictions after 30 Jun.","1","Not Started"),

    ("SAL-1","Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics","P2 — EMI Intelligence","Stream E","Platinum","sales-engine","React Dev + Node Dev","30 Apr 2026",
     5,"Phase 1b: Churn predictor + AI Retention Actions (after AI-3 demo 30 Jun)","AI/ML",
     "After AI-3 demo (30 Jun): integrate churn.signal.detected Kafka consumer. Display churn risk score + SHAP top factors per customer. AI Retention Actions: generate personalised retention offer based on churn reason. Route to account manager alert. Phase 1b ships as demo 14 (16 Jul).","1.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AUD-1
    # ────────────────────────────────────────────────────────────────────────
    ("AUD-1","Safeguarding Summary + FCA Auto-fill","P1 — PS25/12","Stream A-1","Silver","audit-svc","Java Dev 1","04 May 2026",
     1,"FCA Annex R return auto-fill from reconciliation data","Backend",
     "AuditLogQueryPort + FcaReturnPort: aggregate SafeguardingAccount balances and ReconciliationRun results for the reporting month. Auto-populate FCA Annex R fields: total safeguarded funds by currency, coverage ratio by day, reconciliation exceptions count, method (Type A/B/C). Generate XML submission file to FCA schema.","1.5","Not Started"),

    ("AUD-1","Safeguarding Summary + FCA Auto-fill","P1 — PS25/12","Stream A-1","Silver","audit-svc","Java Dev 1","04 May 2026",
     2,"Annual safeguarding audit pack PDF generator","Backend",
     "Generate annual audit pack PDF (FCA PS25/12 requirement). Contents: 12-month coverage ratio chart, reconciliation summary table, exception log with resolutions, trust account holders list, insurance/guarantee details, policy attestations. Use Jinja2 + WeasyPrint. Store in MinIO with 7-year retention tag.","1","Not Started"),

    ("AUD-1","Safeguarding Summary + FCA Auto-fill","P1 — PS25/12","Stream A-1","Silver","audit-svc","Java Dev 1","04 May 2026",
     3,"INSERT-ONLY audit_log with SHA-256 hash chain verification","Database",
     "Verify S0-4 hash chain implementation works under concurrent writes. AuditLogRepositoryPort: INSERT-ONLY — any UPDATE/DELETE attempt raises PermissionDenied. Add HashChainVerifierScheduler: runs nightly, verifies every row's hash against previous, alerts SIEM if chain broken. Test with 100,000-row dataset.","1","Not Started"),

    ("AUD-1","Safeguarding Summary + FCA Auto-fill","P1 — PS25/12","Stream A-1","Silver","audit-svc","Java Dev 1","04 May 2026",
     4,"7-year retention via PostgreSQL row-level security","Database",
     "Implement PG RLS policy on audit_log: SYSTEM_SERVICE role can INSERT only. AUDITOR role can SELECT only. No role can UPDATE or DELETE. Add retention_until computed column: CURRENT_DATE + 7 years. Add nightly job to archive rows older than 7 years to cold storage (MinIO Glacier tier). Verify policy with pg_policies view.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # REC-2
    # ────────────────────────────────────────────────────────────────────────
    ("REC-2","Scheme Reconciliation — CHAPS, SEPA & Card Schemes","P1 — PS25/12","Stream C","Silver","reconciliation-svc","Java Dev 4","05 May 2026",
     1,"CHAPS (ISO 20022 pacs.009) parser and normaliser","Integration",
     "Implement CHAPS ISO 20022 pacs.009 parser as Camel processor plugin into S0-3 framework. Parse Settlement Instructions, map to canonical Transaction model with scheme=CHAPS. Validate IBAN, sort codes. Handle same-day settlement — CHAPS transactions must be reconciled within the same business day.","1.5","Not Started"),

    ("REC-2","Scheme Reconciliation — CHAPS, SEPA & Card Schemes","P1 — PS25/12","Stream C","Silver","reconciliation-svc","Java Dev 4","05 May 2026",
     2,"SEPA (ISO 20022 pacs.008/002) parser and normaliser","Integration",
     "Implement SEPA Credit Transfer (pacs.008) and Return (pacs.002) parsers. Normalise to canonical Transaction: scheme=SEPA_CT or SEPA_DD, IBAN/BIC validation, currency=EUR. Handle D+1 settlement cycle. Map SEPA return reason codes to internal ReconciliationException types.","1.5","Not Started"),

    ("REC-2","Scheme Reconciliation — CHAPS, SEPA & Card Schemes","P1 — PS25/12","Stream C","Silver","reconciliation-svc","Java Dev 4","05 May 2026",
     3,"Visa card scheme settlement file parser","Integration",
     "Implement Visa TC46 settlement file parser. Parse daily net settlement position. Normalise to canonical Transaction: scheme=VISA, type=CARD_SETTLEMENT. Handle interchange fees as separate TransactionFee child entity. Match against EMI card issuing ledger.","1.5","Not Started"),

    ("REC-2","Scheme Reconciliation — CHAPS, SEPA & Card Schemes","P1 — PS25/12","Stream C","Silver","reconciliation-svc","Java Dev 4","05 May 2026",
     4,"Mastercard card scheme settlement file parser","Integration",
     "Implement Mastercard IPM settlement file parser. Parse daily net position. Normalise to canonical Transaction: scheme=MASTERCARD. Handle chargeback records as ReconciliationException (CRITICAL). Match against EMI card issuing ledger with 8-day reconciliation window support.","1.5","Not Started"),

    ("REC-2","Scheme Reconciliation — CHAPS, SEPA & Card Schemes","P1 — PS25/12","Stream C","Silver","reconciliation-svc","Java Dev 4","05 May 2026",
     5,"Agent/distributor handling and scheme mismatch escalation","Backend",
     "Support agent/distributor sub-accounts: map agent transactions to parent EMI account. On scheme mismatch (transaction in scheme file not found in EMI ledger within 8-day window): classify as EXCEPTION, escalate to COMPLIANCE_ANALYST review queue, alert FINANCE_MANAGER. Auto-close exceptions older than 30 days as WRITTEN_OFF.","1","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AI-1
    # ────────────────────────────────────────────────────────────────────────
    ("AI-1","Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate Workflow","P2 — EMI Intelligence","Stream D","Gold","wallet-detective","Python Dev 2","06 May 2026",
     1,"Louvain graph clustering algorithm (Python NetworkX)","AI/ML",
     "ClusterWalletsUseCase: build transaction graph (wallets = nodes, transactions = edges, weight = transaction_amount). Run Louvain community detection (python-louvain library). Assign each wallet a cluster_id. Rerun nightly and on significant new transaction volume (>100 new transactions). Store cluster assignments in wallet_clusters table.","2","Not Started"),

    ("AI-1","Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate Workflow","P2 — EMI Intelligence","Stream D","Gold","wallet-detective","Python Dev 2","06 May 2026",
     2,"Suspicious pattern detection: circular flow, micro-splitting, high velocity","AI/ML",
     "ScoreWalletRiskUseCase: for each cluster, detect: (1) circular flow — transaction graph cycles within cluster, (2) micro-splitting — many small transactions summing to round numbers, (3) high velocity — transaction rate > 3× cluster historical average. Score each pattern 0–100. Overall cluster risk = weighted sum. Apply SHAP (SHAPExplainerPort).","2","Not Started"),

    ("AI-1","Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate Workflow","P2 — EMI Intelligence","Stream D","Gold","wallet-detective","Python Dev 2","06 May 2026",
     3,"Interactive graph visualisation API (D3.js-ready JSON)","Backend",
     "Build graph visualisation API: GET /clusters/{cluster_id}/graph returns D3.js-compatible JSON: {nodes: [{id, wallet_id, risk_score, is_frozen}], links: [{source, target, value, date}]}. Paginate large clusters (>500 nodes). Include cluster-level stats: total_value, transaction_count, risk_band, top_3_patterns.","1","Not Started"),

    ("AI-1","Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate Workflow","P2 — EMI Intelligence","Stream D","Gold","wallet-detective","Python Dev 2","06 May 2026",
     4,"Inspect, Freeze and Escalate actions","Backend",
     "FreezeWalletUseCase: COMPLIANCE_OFFICER role required (S0-1 RBAC). Wallet freeze is irreversible without COMPLIANCE_OFFICER approval. On freeze: update wallet status, publish wallet.cluster.detected event, write to audit_log. Escalate action: auto-create ComplianceCase in compliance-copilot via API call (GOV-3 API contract agreed by 14 Apr).","1.5","Not Started"),

    ("AI-1","Wallet Detective — Graph Visualisation + Inspect/Freeze/Escalate Workflow","P2 — EMI Intelligence","Stream D","Gold","wallet-detective","Python Dev 2","06 May 2026",
     5,"Wallet activity timeline and React frontend","Frontend",
     "Build Wallet Detective React page: cluster list (sorted by risk_score desc), cluster graph viewer (D3.js force-directed graph), selected wallet activity timeline (sorted transactions with type, amount, counterparty), SHAP waterfall chart (S0-2 component), Inspect/Freeze/Escalate action buttons (COMPLIANCE_OFFICER only).","2","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AUD-5
    # ────────────────────────────────────────────────────────────────────────
    ("AUD-5","Breach and Incident Reports","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 May 2026",
     1,"Breach report auto-generation from safeguarding.breach.predicted events","Backend",
     "GenerateBreachReportUseCase: consume safeguarding.breach.predicted Kafka events. For each breach event: generate PDF breach report. Contents: breach timestamp, predicted coverage at breach, hours to breach, SHAP top 5 factors, recommended actions (increase safeguarding balance / reduce e-money outstanding). Store in MinIO.","1","Not Started"),

    ("AUD-5","Breach and Incident Reports","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 May 2026",
     2,"Incident report from case.escalated events","Backend",
     "GenerateIncidentReportUseCase: consume case.escalated Kafka events. Generate PDF incident report: incident type, affected wallets/merchants, timeline of events, actions taken, regulatory obligation (SAR filed: Y/N). Store in MinIO with 7-year retention.","0.5","Not Started"),

    ("AUD-5","Breach and Incident Reports","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 May 2026",
     3,"Email trigger and SIEM notification","Integration",
     "On breach/incident report generated: (1) email COMPLIANCE_OFFICER via SendGrid with PDF attachment and urgency flag, (2) publish to SIEM (SiemPublisherPort) with severity=HIGH for breach, severity=MEDIUM for incident. SIEM integration: OpenSearch index emi-alerts-{date}. SLA: email delivered within 60 seconds of event.","0.5","Not Started"),

    ("AUD-5","Breach and Incident Reports","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 May 2026",
     4,"Incident timeline UI in Compliance Dashboard","Frontend",
     "Add Incidents tab to Compliance Dashboard. Timeline view: chronological list of breach + incident events. Each row: timestamp, type (BREACH/INCIDENT), severity, PDF download link, status (REPORTED/ACKNOWLEDGED/RESOLVED). Filter by date range, type, severity. Resolve action: COMPLIANCE_OFFICER marks incident as resolved with resolution note.","1","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # GOV-1
    # ────────────────────────────────────────────────────────────────────────
    ("GOV-1","Governance Hub — All 4 Tabs (PS25/12 Governance Controls)","P3 — Governance","Stream B","Silver","governance-svc","Java Dev 3","27 May 2026",
     1,"Tab 1: Insurance & Guarantee Arrangements — FCA rules engine","Backend",
     "Implement FCA safeguarding method validation: Type A (bank segregation), Type B (insurance policy), Type C (bank guarantee). Rules engine: validate method meets PS25/12 requirements, check coverage adequacy (policy limit ≥ total e-money outstanding). Kafka IN: fx.rate.updated — recalculate multi-currency insurance coverage on each rate update.","2","Not Started"),

    ("GOV-1","Governance Hub — All 4 Tabs (PS25/12 Governance Controls)","P3 — Governance","Stream B","Silver","governance-svc","Java Dev 3","27 May 2026",
     2,"Tab 2: Acknowledgement Letters — Jinja2 PDF template library","Backend",
     "Build library of FCA-required letter templates: Initial Safeguarding Notification, Annual Review Letter, Breach Notification Letter, Resolution Letter. Each template: Jinja2 + WeasyPrint. Versioned — each letter stored with version_id, created_by, approved_by (4-eyes), status (DRAFT/APPROVED/SENT). Store in MinIO.","1.5","Not Started"),

    ("GOV-1","Governance Hub — All 4 Tabs (PS25/12 Governance Controls)","P3 — Governance","Stream B","Silver","governance-svc","Java Dev 3","27 May 2026",
     3,"Tab 3: Policies & Procedures Repository — MinIO + approval workflow","Backend",
     "Document store: upload policy documents to MinIO, version-controlled (v1, v2, v3...). Approval workflow: COMPLIANCE_OFFICER submits → second COMPLIANCE_OFFICER approves (4-eyes). Version diff viewer: highlight changes between versions (difflib). SHA-256 hash per document version stored in audit_log. Document expiry alerts: 30 days before review date.","2","Not Started"),

    ("GOV-1","Governance Hub — All 4 Tabs (PS25/12 Governance Controls)","P3 — Governance","Stream B","Silver","governance-svc","Java Dev 3","27 May 2026",
     4,"Tab 4: Third-Party Due Diligence Management","Backend",
     "CRUD for third-party agreements: counterparty name, agreement type (banking, insurance, payment scheme), start/end date, responsible contact, review status. 30-day expiry alert: email COMPLIANCE_OFFICER 30 days before contract end. Status workflow: ACTIVE / UNDER_REVIEW / EXPIRED. Store in governance schema.","1.5","Not Started"),

    ("GOV-1","Governance Hub — All 4 Tabs (PS25/12 Governance Controls)","P3 — Governance","Stream B","Silver","governance-svc","Java Dev 3","27 May 2026",
     5,"Governance Hub React UI — 4-tab layout","Frontend",
     "Build Governance Hub React page with 4 tab navigation. Each tab: data table + action buttons + form modals. Shared: document viewer modal (PDF preview), version history sidebar, approval action (COMPLIANCE_OFFICER MFA required). Responsive layout. Accessible (WCAG 2.1 AA).","2","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # GOV-2
    # ────────────────────────────────────────────────────────────────────────
    ("GOV-2","Regulatory Change Scanner","P3 — Governance","Stream C","Platinum","governance-svc","Java Dev 4","27 May 2026",
     1,"NLP pipeline: FCA/PRA publication scanning","AI/ML",
     "RegulatoryFeedPort: scheduled job (daily at 08:00) fetches FCA and PRA RSS feeds + API publications. NLP pipeline: (1) sentence tokenisation, (2) entity extraction (regulation names, dates, requirements), (3) relevance classifier (is this publication relevant to EMIs?). Filter irrelevant publications. Store raw + processed in governance schema.","2","Not Started"),

    ("GOV-2","Regulatory Change Scanner","P3 — Governance","Stream C","Platinum","governance-svc","Java Dev 4","27 May 2026",
     2,"Regulatory diff detection and obligation extraction","AI/ML",
     "Compare new publication against previous version (if update). Diff detection: highlight new obligations (MUST/SHALL language), removed exemptions, changed thresholds. Extract structured obligation: {requirement_text, regulation_id, effective_date, impact_level (HIGH/MEDIUM/LOW)}. Store in regulatory_obligations table.","2","Not Started"),

    ("GOV-2","Regulatory Change Scanner","P3 — Governance","Stream C","Platinum","governance-svc","Java Dev 4","27 May 2026",
     3,"Alert COMPLIANCE_OFFICER on new obligations","Integration",
     "On new HIGH impact obligation detected: (1) email COMPLIANCE_OFFICER with obligation summary + effective date + recommended action, (2) create task in Governance Hub (Tab 4: Third-Party or policies), (3) publish to SIEM (severity=HIGH). On MEDIUM impact: email only. On LOW impact: dashboard notification only.","1","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AI-2
    # ────────────────────────────────────────────────────────────────────────
    ("AI-2","Merchant Risk Analyser (Full Module)","Remaining","Stream D","Gold","merchant-risk","Python Dev 1 + 2","02 Jun 2026",
     1,"MerchantProfile aggregate and deterministic scoring (9 factors)","Backend",
     "MerchantProfile aggregate: MerchantScoringFactor child entities (one per factor), DnaScore child entity (may be absent — pending). Deterministic scoring rules: (1) business_type_risk, (2) transaction_volume_trend, (3) chargeback_rate, (4) geographic_risk, (5) settlement_delay, (6) customer_complaint_rate, (7) counterparty_concentration, (8) sector_regulatory_risk, (9) onboarding_flags. Score 0–100 per factor. Total = weighted sum.","2","Not Started"),

    ("AI-2","Merchant Risk Analyser (Full Module)","Remaining","Stream D","Gold","merchant-risk","Python Dev 1 + 2","02 Jun 2026",
     2,"NLP DNA scoring: spaCy + Random Forest","AI/ML",
     "ScoreMerchantDNAUseCase: analyse merchant website content, transaction descriptions, and business registration data using spaCy NER. Extract features: product_categories, customer_segments, geographic_footprint, regulatory_mentions. Train Random Forest classifier on labelled merchant dataset. Output: dna_risk_score 0–100 with confidence. MLflow experiment tracking.","2","Not Started"),

    ("AI-2","Merchant Risk Analyser (Full Module)","Remaining","Stream D","Gold","merchant-risk","Python Dev 1 + 2","02 Jun 2026",
     3,"Risk band and automated monitoring frequency adjustment","Backend",
     "Overall risk_band = max(deterministic_score, dna_score) mapped to band: LOW (<40), MEDIUM (40–74), HIGH (≥75). FlagHighRiskMerchantUseCase: HIGH → alert COMPLIANCE_ANALYST, increase monitoring to daily. MEDIUM → weekly monitoring. LOW → monthly. Monitoring schedule stored in merchant_monitoring_schedule table. Publish merchant.risk.scored Kafka event on every score update.","1","Not Started"),

    ("AI-2","Merchant Risk Analyser (Full Module)","Remaining","Stream D","Gold","merchant-risk","Python Dev 1 + 2","02 Jun 2026",
     4,"SHAP explainability on every score","AI/ML",
     "Apply SHAPExplainerPort (S0-2) to every merchant risk prediction. SHAP TreeExplainer for Random Forest DNA model. SHAP LinearExplainer for deterministic scoring. Return top 5 contributing factors per score. Store in audit_log. Display in Merchant Risk dashboard as SHAP waterfall chart.","0.5","Not Started"),

    ("AI-2","Merchant Risk Analyser (Full Module)","Remaining","Stream D","Gold","merchant-risk","Python Dev 1 + 2","02 Jun 2026",
     5,"Schema lock by 27 May — GOV-3 and OB suite dependency","Backend",
     "AI-2 data model must be frozen by end of Int Test (27 May). Schema: merchant_profiles (id, deterministic_score, dna_score, risk_band, last_scored_at), merchant_scoring_factors (factor_name, score, weight), merchant_dna_scores (score, confidence, shap_values JSONB). Commit schema migration, lock Flyway migration file, notify GOV-3 and OB teams.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AUD-4
    # ────────────────────────────────────────────────────────────────────────
    ("AUD-4","Merchant Risk Analysis Report","Remaining","Stream A-2","Platinum","audit-svc","Java Dev 2","04 Jun 2026",
     1,"Auto-generate merchant risk PDF report from Kafka events","Backend",
     "MerchantRiskReportUseCase: consume merchant.risk.scored Kafka events. Aggregate: portfolio risk distribution (% LOW/MEDIUM/HIGH), top 10 highest risk merchants, score trend over time (30/60/90 days), monitoring schedule compliance. Generate PDF using Jinja2 + WeasyPrint.","1.5","Not Started"),

    ("AUD-4","Merchant Risk Analysis Report","Remaining","Stream A-2","Platinum","audit-svc","Java Dev 2","04 Jun 2026",
     2,"SHAP breakdown and risk trend charts in PDF","Backend",
     "Embed per-merchant SHAP waterfall charts (top 5 factors) as PNG images in the PDF report. Include 90-day risk score trend line chart per merchant (matplotlib). Insert into AuditLogRepositoryPort (INSERT-ONLY) with 7-year retention tag.","1","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # REC-3
    # ────────────────────────────────────────────────────────────────────────
    ("REC-3","Intelligence Hub Dashboard + RBAC Management UI","Remaining","Stream B","Silver","intelligence-hub","Java Dev 3","19 Jun 2026",
     1,"Redis read-model aggregation layer (no direct DB queries)","Backend",
     "Intelligence Hub reads exclusively from Redis pre-computed scores (never queries PostgreSQL directly). Spring @Scheduled jobs (every 5min): compute KPI tiles from SAF-1/2 data (coverage_ratio, breach_probability), from REC-1/2 (match_rate per scheme), from AI-1 (threat_level = max cluster risk_score), from GOV-1 (governance_score). Store as Redis hashes with 10-min TTL.","1.5","Not Started"),

    ("REC-3","Intelligence Hub Dashboard + RBAC Management UI","Remaining","Stream B","Silver","intelligence-hub","Java Dev 3","19 Jun 2026",
     2,"5 KPI tiles and Reconciliation Pulse panel","Frontend",
     "Build Intelligence Hub React page. Row 1: 5 KPI tiles — Transactions Today, Active Wallets, Settlement Queue, Safeguarding Health gauge (colour: green/amber/red based on coverage ratio), Threat Level (colour: green/amber/red based on AI-1 cluster risk). Row 2: Reconciliation Pulse — per-scheme match rates (BACS, FPS, CHAPS, SEPA, Visa, MC) as horizontal bar charts.","1.5","Not Started"),

    ("REC-3","Intelligence Hub Dashboard + RBAC Management UI","Remaining","Stream B","Silver","intelligence-hub","Java Dev 3","19 Jun 2026",
     3,"Smart Action Feed and Governance Snapshot","Frontend",
     "Smart Action Feed: real-time list of AI-generated recommended actions from all services (breach alerts, unmatched transactions, high risk merchants, wallet clusters). Prioritised by urgency. Governance Snapshot: 5 PS25/12 compliance scores from GOV-1 (insurance, letters, policies, third-party, reconciliation) as traffic light indicators.","1","Not Started"),

    ("REC-3","Intelligence Hub Dashboard + RBAC Management UI","Remaining","Stream B","Silver","intelligence-hub","Java Dev 3","19 Jun 2026",
     4,"RBAC Management UI","Frontend",
     "Build RBAC Management tab: user list with roles (read-only for OPERATIONS, editable for SUPER_ADMIN). Add/remove users, assign/revoke roles. Show last login, MFA status, active sessions. SUPER_ADMIN can force logout. COMPLIANCE_OFFICER role changes require 4-eyes approval. Audit every role change to audit_log.","1","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AUD-3
    # ────────────────────────────────────────────────────────────────────────
    ("AUD-3","Reconciliation Summary + Transaction Monitoring Report","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 Jun 2026",
     1,"Scheduled weekly reconciliation summary report","Backend",
     "ReconciliationReportUseCase: scheduled every Monday at 07:00. Aggregate: total transactions processed, match rate by scheme, exception counts (LOW/MEDIUM/CRITICAL) by type, average resolution time, outstanding unmatched items. Generate PDF. Email to FINANCE_MANAGER + COMPLIANCE_OFFICER. Store in MinIO.","1.5","Not Started"),

    ("AUD-3","Reconciliation Summary + Transaction Monitoring Report","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 Jun 2026",
     2,"Flagged transaction drill-down and unmatched queue review UI","Frontend",
     "TransactionMonitoringReportUseCase: build transaction monitoring UI. Flagged transactions: filter by scheme, date range, exception type, amount threshold. Click row → full transaction detail with match history, exception trail, resolution actions. Unmatched queue: sortable by aging (hours), resolve action (OPERATIONS_MANAGER role), bulk resolve option.","1.5","Not Started"),

    ("AUD-3","Reconciliation Summary + Transaction Monitoring Report","Remaining","Stream A-1","Silver","audit-svc","Java Dev 1","22 Jun 2026",
     3,"PDF/Excel export","Backend",
     "Export weekly report to: (1) PDF via Jinja2 + WeasyPrint with embedded charts (scheme match rate chart, exception trend chart), (2) Excel via openpyxl with raw data on Sheet 1 and charts on Sheet 2. Both formats stored in MinIO. Signed download URL valid for 24 hours.","0.5","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # OB-1/2/3
    # ────────────────────────────────────────────────────────────────────────
    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     1,"OB-1: 8-step onboarding wizard with OTP verification","Frontend",
     "Build 8-step wizard: (1) Business Details, (2) Director/UBO Information, (3) Business Activity + Product Description, (4) Document Upload (company certificate, ID docs), (5) OTP Verification (mobile + email), (6) Liveness Check (selfie + ID match), (7) Agreement to Terms, (8) Submission Confirmation. Progress bar, save-and-resume. Mobile responsive.","3","Not Started"),

    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     2,"OB-1: AI document extraction via OCR pipeline","AI/ML",
     "RunKYCCheckUseCase: on document upload, route to OCR pipeline (Python Tesseract + post-processing). Extract: company registration number, director names, date of incorporation, registered address. Confidence score per field. Fields with confidence <0.80: flag for manual review. Store extracted data + original document in MinIO. Write to audit_log.","2","Not Started"),

    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     3,"OB-2: 13 automated KYC/KYB checks","Backend",
     "Implement 13 KYC/KYB checks via kyc-adapter + aml-adapter (Resilience4j circuit breakers on each external call): (1) Companies House company status, (2) Director sanctions screening, (3) Director PEP check, (4) UBO identity verification, (5) AML adverse media, (6) Business address verification, (7) VAT registration check, (8) FCA authorisation check, (9) CIFAS fraud database, (10) Credit bureau check, (11) Liveness + face match, (12) Document authenticity, (13) Geographic risk score. Each check: PASS/FAIL/REFER + evidence stored.","4","Not Started"),

    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     4,"OB-2: Risk-Adaptive KYC/KYB engine and UBO ownership mapping","Backend",
     "Risk-Adaptive KYC/KYB: if business_type_risk=HIGH or geographic_risk=HIGH → trigger enhanced due diligence (EDD) checks. UBO ownership graph: visualise corporate ownership structure (graph traversal). Detect circular ownership. Flag UBOs with >25% ownership for individual KYC checks. OnboardingApplication aggregate: 4-eyes approval for A/B/C decision (terminal once set — only SUPER_ADMIN can override via exception workflow).","3","Not Started"),

    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     5,"OB-3: Analyst dashboard — onboarding status pipeline","Frontend",
     "Build Analyst Dashboard: Kanban-style pipeline — stages: SUBMITTED → DOCUMENT_REVIEW → KYC_CHECKS → RISK_ASSESSMENT → DECISION_PENDING → APPROVED/DECLINED/REFERRED. Each card: applicant name, business type, time in stage, risk indicator. Click card → Application Detail View. Filter by stage, risk band, date submitted, assigned analyst. Assign application to analyst.","3","Not Started"),

    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     6,"OB-3: Application Detail View — full KYC/KYB review workspace","Frontend",
     "Application Detail View tabs: (1) Onboarding Summary (extracted data + OCR confidence), (2) KYC/KYB Results (13 checks with evidence links), (3) Risk Journey (adaptive KYC path taken, EDD flags), (4) UBO Ownership Map (interactive graph), (5) Decision (A=Approved/B=Referred/C=Declined with reason, 4-eyes approval UI). Write every analyst action to audit_log.","3","Not Started"),

    ("OB-1/2/3","Onboarding Full Suite (Single Release — OB-1 + OB-2 + OB-3)","P4 — Onboarding","Stream E","Gold","onboarding-svc + kyc-adapter + aml-adapter","React Dev + Node Dev","23 Jun 2026",
     7,"AI-2 merchant scoring integration (schema lock by 27 May)","Integration",
     "After AI-2 schema lock (27 May): integrate merchant risk pre-scoring into onboarding workflow. On submission: auto-trigger AI-2 merchant risk score for the applying business. Display deterministic + DNA scores in Application Detail View → Risk Journey tab. HIGH risk triggers EDD automatically. Requires AI-2 schema to be stable.","2","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # AI-3
    # ────────────────────────────────────────────────────────────────────────
    ("AI-3","EMI Sales — Customer Portfolio + Churn Predictor + SHAP Layer","Remaining","Stream D","Platinum","churn-predictor + sales-engine","Python Dev 1 + 2","30 Jun 2026",
     1,"XGBoost churn prediction model — MLflow lifecycle","AI/ML",
     "ChurnPredictionUseCase: train XGBoost classifier on synthetic + historical customer data. Features: account_age_days, transaction_frequency_trend, support_ticket_count, ai2_merchant_risk_score, case_escalated_count. MLflow lifecycle: (1) STAGING (synthetic data, automated tests), (2) SHADOW (runs parallel, predictions not shown), (3) PRODUCTION (predictions shown, SHAP required). Retrain trigger: accuracy drop >5% or 500+ new labelled samples.","2","Not Started"),

    ("AI-3","EMI Sales — Customer Portfolio + Churn Predictor + SHAP Layer","Remaining","Stream D","Platinum","churn-predictor + sales-engine","Python Dev 1 + 2","30 Jun 2026",
     2,"SHAP layer on every churn prediction","AI/ML",
     "Apply SHAPExplainerPort (S0-2) using SHAP TreeExplainer for XGBoost. Return top 5 churn risk factors per customer. Factors displayed in Customer 360 View as SHAP waterfall chart. Publish churn.signal.detected Kafka event with embedded SHAP values for consumption by SAL-1 Phase 1b.","0.5","Not Started"),

    ("AI-3","EMI Sales — Customer Portfolio + Churn Predictor + SHAP Layer","Remaining","Stream D","Platinum","churn-predictor + sales-engine","Python Dev 1 + 2","30 Jun 2026",
     3,"Customer Portfolio View and Customer 360 View","Frontend",
     "Customer Portfolio View: paginated table of all customers with columns: name, tier, churn_risk_band (HIGH/MEDIUM/LOW), ai2_merchant_risk_band, last_transaction_date, MRR. Sortable, filterable. Customer 360 View: click customer → full detail: account summary, transaction history, churn score trend, SHAP waterfall, active campaigns, case history.","2","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # GOV-3
    # ────────────────────────────────────────────────────────────────────────
    ("GOV-3","Compliance Co-Pilot — SAR Generator + AML Case Workflow","P3 — Governance","Stream C","Platinum","compliance-copilot","Java Dev 4","01 Jul 2026",
     1,"ComplianceCase aggregate with immutable SAR state","Backend",
     "EscalateCaseUseCase: ComplianceCase aggregate. States: OPEN → UNDER_INVESTIGATION → ESCALATED → SAR_FILED / CLOSED. Invariant: once SAR_FILED, status is immutable (only SUPER_ADMIN can reopen via exception). SAR submission: COMPLIANCE_OFFICER role only. 4-eyes: submitter ≠ approver (same as S0-1 rule). Write every state transition to audit_log.","1.5","Not Started"),

    ("GOV-3","Compliance Co-Pilot — SAR Generator + AML Case Workflow","P3 — Governance","Stream C","Platinum","compliance-copilot","Java Dev 4","01 Jul 2026",
     2,"Jinja2 SAR template generator (no external LLM)","Backend",
     "GenerateSARUseCase: generate SAR draft using Jinja2 template engine (no external LLM API call — data sovereignty: GDPR Art 28, POCA 2002 tipping-off, FCA PS25/12 data residency). Template fields auto-populated from ComplianceCase data: suspect details, transaction summary, suspicious indicators, timeline, investigator notes. COMPLIANCE_OFFICER reviews + edits before submission. All data stays within deployment boundary.","2","Not Started"),

    ("GOV-3","Compliance Co-Pilot — SAR Generator + AML Case Workflow","P3 — Governance","Stream C","Platinum","compliance-copilot","Java Dev 4","01 Jul 2026",
     3,"AML case workflow UI: open → investigate → escalate → close/SAR","Frontend",
     "Build AML Case Management UI: case list (sortable by risk, date opened, status), case detail view (timeline, linked wallets/merchants, evidence attachments, investigator notes, SAR draft tab). Actions: Assign Analyst, Add Evidence, Escalate, Generate SAR Draft, Submit SAR (COMPLIANCE_OFFICER + 4-eyes). POCA 2002 tipping-off warning displayed on SAR submission.","2.5","Not Started"),

    ("GOV-3","Compliance Co-Pilot — SAR Generator + AML Case Workflow","P3 — Governance","Stream C","Platinum","compliance-copilot","Java Dev 4","01 Jul 2026",
     4,"RunPolicyNLPUseCase: policy Q&A for investigation support","AI/ML",
     "RunPolicyNLPUseCase: keyword + semantic search over Policies & Procedures repository (GOV-1 Tab 3). On analyst question (e.g., 'what is our SAR threshold for structuring?'): retrieve relevant policy section, return quoted text + document reference. No generative AI — retrieval-only, data stays local. Display in SAR investigation workspace sidebar.","1","Not Started"),

    ("GOV-3","Compliance Co-Pilot — SAR Generator + AML Case Workflow","P3 — Governance","Stream C","Platinum","compliance-copilot","Java Dev 4","01 Jul 2026",
     5,"Risk profile feedback loop: case close → AI-2 + AI-3 update","Integration",
     "On case close/SAR filed (case.escalated Kafka event): (1) trigger AI-2 to increase merchant monitoring frequency for involved merchants, (2) trigger AI-3 to flag involved customers as HIGH churn risk and include case_escalated_count in next model retrain. Event schema agreed by 14 Apr (Sprint 0 end). GOV-3 publishes case.escalated event; AI-2 and AI-3 consume.","1","Not Started"),

    # ────────────────────────────────────────────────────────────────────────
    # PS25-4
    # ────────────────────────────────────────────────────────────────────────
    ("PS25-4","Scenario Lab / Forecast Simulator + Threshold Settings","Remaining","Stream A-1","Platinum","safeguarding-svc + governance-svc","Java Dev 1 + React Dev","16 Jul 2026",
     1,"Interactive ARIMA forecast simulator (SafeguardingForecastPort)","Backend",
     "SafeguardingForecastPort: what-if simulation API. Input: scenario parameters (assumed_balance_change, assumed_emoney_growth_rate, fx_rate_assumption). Returns: simulated 24h coverage forecast using SAF-1 ARIMA model with modified inputs. Response includes: coverage_ratio per hour, breach_probability, comparison to baseline forecast. Latency target: <500ms.","2","Not Started"),

    ("PS25-4","Scenario Lab / Forecast Simulator + Threshold Settings","Remaining","Stream A-1","Platinum","safeguarding-svc + governance-svc","Java Dev 1 + React Dev","16 Jul 2026",
     2,"Multi-scenario comparison UI","Frontend",
     "Scenario Lab React page: define up to 5 named scenarios simultaneously. Each scenario: input sliders (balance change %, e-money growth %, FX rate %). Side-by-side comparison chart: coverage_ratio over 24h for each scenario. Highlight: hour at which each scenario breaches threshold. Export comparison as PDF.","2","Not Started"),

    ("PS25-4","Scenario Lab / Forecast Simulator + Threshold Settings","Remaining","Stream A-1","Platinum","safeguarding-svc + governance-svc","Java Dev 1 + React Dev","16 Jul 2026",
     3,"Configurable breach thresholds stored in governance-svc","Backend",
     "Threshold Settings UI: configure Safe / Early Warning / Hard Breach thresholds per firm. Stored in governance.policies_procedures table (links GOV-1). Threshold changes require COMPLIANCE_OFFICER approval (4-eyes). Each change written to audit_log with old/new values. Changes take effect immediately on SAF-1 breach predictor. Default: Safe ≥105%, Warning ≤103%, Breach <100%.","1","Not Started"),

]


# ══════════════════════════════════════════════════════════════════════════════
# BUILD WORKBOOK
# ══════════════════════════════════════════════════════════════════════════════
wb = openpyxl.Workbook()

# ────────────────────────────────────────────────────────────────────────────
# SHEET 1 — DETAILED TASK LIST
# ────────────────────────────────────────────────────────────────────────────
ws = wb.active
ws.title = "Detailed Task List"
ws.sheet_view.showGridLines = False

COLS = [
    ("Task ID",      12),
    ("Story ID",     10),
    ("Story Name",   32),
    ("Priority",     18),
    ("Stream",       11),
    ("Tier",          9),
    ("Service",      20),
    ("Owner",        20),
    ("Demo Date",    13),
    ("Task #",        7),
    ("Task Name",    34),
    ("Category",     14),
    ("Description",  58),
    ("Est. Days",    10),
    ("Status",       13),
]

for ci, (_, w) in enumerate(COLS, 1):
    ws.column_dimensions[get_column_letter(ci)].width = w

ws.freeze_panes = "C3"
ws.row_dimensions[1].height = 26
ws.row_dimensions[2].height = 32

# Title row
ws.merge_cells(f"A1:{get_column_letter(len(COLS))}1")
c = ws["A1"]
c.value = (
    "TSG 360 EMI — Detailed Task List  ·  All Stories Broken into Individual Tasks  ·  "
    "7 Apr → 16 Jul 2026  ·  FCA PS25/12 Go-Live: 7 May 2026"
)
c.fill = fill(NAVY)
c.font = fnt(bold=True, color=WHITE, size=12)
c.alignment = aln(h="center", wrap=False)

# Header row
headers = [c[0] for c in COLS]
for ci, h in enumerate(headers, 1):
    cell = ws.cell(row=2, column=ci)
    cell.value = h
    cell.fill = fill(BLUE)
    cell.font = fnt(bold=True, color=WHITE, size=9.5)
    cell.alignment = aln(h="center")
    cell.border = bdr("1E6AC2")

# ── Track story groups for banded rows ───────────────────────────────────────
story_group = {}
group_idx = 0
for t in TASKS:
    if t[0] not in story_group:
        story_group[t[0]] = group_idx % 2
        group_idx += 1

# Data rows
for ri, t in enumerate(TASKS):
    (story_id, story_name, priority, stream, tier, service, owner,
     demo_date, task_num, task_name, category, description, est_days, status) = t

    row_num = ri + 3
    alt = story_group[story_id]  # group-based banding
    base_bg = LIGHT_BLUE if alt else WHITE

    task_id = f"{story_id}.{task_num}"

    vals = [task_id, story_id, story_name, priority, stream, tier,
            service, owner, demo_date, task_num, task_name, category,
            description, est_days, status]

    for ci, val in enumerate(vals, 1):
        cell = ws.cell(row=row_num, column=ci)
        cell.value = val
        cell.border = bdr()
        cell.font = fnt(size=9)

        col_name = headers[ci - 1]

        if col_name == "Task ID":
            cell.fill = fill(NAVY)
            cell.font = fnt(bold=True, color=WHITE, size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Story ID":
            pf, fc = PRIORITY_FILL.get(priority, (base_bg, "000000"))
            cell.fill = fill(pf)
            cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Priority":
            pf, fc = PRIORITY_FILL.get(priority, (base_bg, "000000"))
            cell.fill = fill(pf)
            cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center", wrap=False)
        elif col_name == "Tier":
            tf, fc = TIER_FILL.get(tier, (base_bg, "000000"))
            cell.fill = fill(tf)
            cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Category":
            cf, fc = CAT_FILL.get(category, (base_bg, "000000"))
            cell.fill = fill(cf)
            cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Demo Date":
            cell.fill = fill(LIGHT_GREEN)
            cell.font = fnt(bold=True, color=GREEN, size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Task #":
            cell.fill = fill(base_bg)
            cell.font = fnt(bold=True, size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Est. Days":
            cell.fill = fill(LIGHT_AMB)
            cell.font = fnt(bold=True, color="7B5800", size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Status":
            cell.fill = fill("FFF3CD")
            cell.font = fnt(color="856404", size=9)
            cell.alignment = aln(h="center")
        elif col_name == "Task Name":
            cell.fill = fill(base_bg)
            cell.font = fnt(bold=True, size=9)
            cell.alignment = aln(wrap=True)
        elif col_name == "Description":
            cell.fill = fill(base_bg)
            cell.alignment = aln(wrap=True)
        else:
            cell.fill = fill(base_bg)
            cell.alignment = aln(wrap=True)

    ws.row_dimensions[row_num].height = 80

# ────────────────────────────────────────────────────────────────────────────
# SHEET 2 — STORY SUMMARY (one row per story)
# ────────────────────────────────────────────────────────────────────────────
ws2 = wb.create_sheet("Story Summary")
ws2.sheet_view.showGridLines = False

STORIES_META = {}
for t in TASKS:
    sid = t[0]
    if sid not in STORIES_META:
        STORIES_META[sid] = {
            "name": t[1], "priority": t[2], "stream": t[3],
            "tier": t[4], "service": t[5], "owner": t[6], "demo": t[7],
            "tasks": 0, "total_est": 0.0,
        }
    STORIES_META[sid]["tasks"] += 1
    try:
        STORIES_META[sid]["total_est"] += float(str(t[13]).split("–")[-1])
    except Exception:
        pass

S_COLS = [
    ("Story ID", 11), ("Story Name", 38), ("Priority", 18),
    ("Stream", 11), ("Tier", 10), ("Service", 22), ("Owner", 22),
    ("Demo Date", 14), ("# Tasks", 9), ("Total Est. Days", 15),
]
for ci, (_, w) in enumerate(S_COLS, 1):
    ws2.column_dimensions[get_column_letter(ci)].width = w

ws2.freeze_panes = "B3"
ws2.merge_cells(f"A1:{get_column_letter(len(S_COLS))}1")
c2 = ws2["A1"]
c2.value = "TSG 360 EMI — Story Summary (task counts + estimated days)"
c2.fill = fill(NAVY)
c2.font = fnt(bold=True, color=WHITE, size=12)
c2.alignment = aln(h="center", wrap=False)
ws2.row_dimensions[1].height = 24

for ci, (h, _) in enumerate(S_COLS, 1):
    cell = ws2.cell(row=2, column=ci)
    cell.value = h
    cell.fill = fill(BLUE)
    cell.font = fnt(bold=True, color=WHITE, size=9.5)
    cell.alignment = aln(h="center")
    cell.border = bdr("1E6AC2")
ws2.row_dimensions[2].height = 28

for ri, (sid, meta) in enumerate(STORIES_META.items(), 3):
    alt = ri % 2 == 0
    bg = LIGHT_BLUE if alt else WHITE
    vals = [sid, meta["name"], meta["priority"], meta["stream"],
            meta["tier"], meta["service"], meta["owner"], meta["demo"],
            meta["tasks"], round(meta["total_est"], 1)]
    for ci, val in enumerate(vals, 1):
        cell = ws2.cell(row=ri, column=ci)
        cell.value = val
        cell.border = bdr()
        cell.font = fnt(size=9)
        col_h = S_COLS[ci-1][0]
        if col_h == "Story ID":
            pf, fc = PRIORITY_FILL.get(meta["priority"], (bg, "000000"))
            cell.fill = fill(pf); cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center")
        elif col_h == "Priority":
            pf, fc = PRIORITY_FILL.get(meta["priority"], (bg, "000000"))
            cell.fill = fill(pf); cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center", wrap=False)
        elif col_h == "Tier":
            tf, fc = TIER_FILL.get(meta["tier"], (bg, "000000"))
            cell.fill = fill(tf); cell.font = fnt(bold=True, color=fc, size=9)
            cell.alignment = aln(h="center")
        elif col_h == "Demo Date":
            cell.fill = fill(LIGHT_GREEN); cell.font = fnt(bold=True, color=GREEN, size=9)
            cell.alignment = aln(h="center")
        elif col_h in ("# Tasks", "Total Est. Days"):
            cell.fill = fill(LIGHT_AMB); cell.font = fnt(bold=True, color="7B5800", size=9)
            cell.alignment = aln(h="center")
        else:
            cell.fill = fill(bg); cell.alignment = aln(wrap=True)
    ws2.row_dimensions[ri].height = 32

# totals row
tr = len(STORIES_META) + 3
ws2.cell(row=tr, column=1).value = "TOTAL"
ws2.cell(row=tr, column=1).fill = fill(NAVY)
ws2.cell(row=tr, column=1).font = fnt(bold=True, color=WHITE, size=10)
ws2.merge_cells(f"B{tr}:H{tr}")
ws2.cell(row=tr, column=2).value = f"{len(STORIES_META)} stories  ·  267 Story Points  ·  7 Apr → 16 Jul 2026"
ws2.cell(row=tr, column=2).fill = fill(NAVY)
ws2.cell(row=tr, column=2).font = fnt(bold=True, color=WHITE, size=10)
ws2.cell(row=tr, column=2).alignment = aln(h="center")
total_tasks = len(TASKS)
ws2.cell(row=tr, column=9).value = total_tasks
ws2.cell(row=tr, column=9).fill = fill(NAVY)
ws2.cell(row=tr, column=9).font = fnt(bold=True, color=WHITE, size=10)
ws2.cell(row=tr, column=9).alignment = aln(h="center")
ws2.cell(row=tr, column=10).fill = fill(NAVY)

# ────────────────────────────────────────────────────────────────────────────
# SHEET 3 — DEMO CALENDAR (same as before)
# ────────────────────────────────────────────────────────────────────────────
ws3 = wb.create_sheet("Demo Calendar")
ws3.sheet_view.showGridLines = False

CALENDAR = [
    ("Demo 1",          "29 Apr 2026", "SAF-2, REC-1",                     "16",  BLUE),
    ("Demo 2",          "30 Apr 2026", "SAF-1, AUD-2, SAL-1",              "29",  BLUE),
    ("Demo 3",          "4–5 May 2026","AUD-1 (4 May),  REC-2 (5 May)",    "29",  BLUE),
    ("Demo 4",          "6 May 2026",  "AI-1",                              "21",  BLUE),
    ("PS25/12 GO-LIVE", "7 May 2026",  "All PS25/12 pods — Blue-Green",     "—",   GREEN),
    ("Demo 5",          "22 May 2026", "AUD-5",                             "5",   GREY_MID),
    ("Demo 6",          "27 May 2026", "GOV-1, GOV-2",                     "29",  GOLD_COL),
    ("Demo 7",          "2 Jun 2026",  "AI-2",                              "13",  GREY_MID),
    ("Demo 8",          "4 Jun 2026",  "AUD-4",                             "8",   GREY_MID),
    ("Demo 9",          "19 Jun 2026", "REC-3",                             "8",   GREY_MID),
    ("Demo 10",         "22 Jun 2026", "AUD-3",                             "8",   GREY_MID),
    ("Demo 11",         "23 Jun 2026", "OB-1/2/3",                          "34",  GREEN),
    ("Demo 12",         "30 Jun 2026", "AI-3",                              "21",  GREY_MID),
    ("Demo 13",         "1 Jul 2026",  "GOV-3",                             "21",  GOLD_COL),
    ("Demo 14 (FINAL)", "16 Jul 2026", "PS25-4,  SAL-1 Phase 1b",          "13",  ORANGE),
]

for ci, w in [(1,18),(2,16),(3,42),(4,10)]:
    ws3.column_dimensions[get_column_letter(ci)].width = w

ws3.merge_cells("A1:D1")
h = ws3["A1"]
h.value = "TSG 360 EMI — Master Demo Calendar  ·  7 Apr → 16 Jul 2026"
h.fill = fill(NAVY); h.font = fnt(bold=True, color=WHITE, size=13)
h.alignment = aln(h="center", wrap=False)
ws3.row_dimensions[1].height = 26

for ci, hdr in enumerate(["Demo", "Date", "Stories", "Story Points"], 1):
    c = ws3.cell(row=2, column=ci)
    c.value = hdr; c.fill = fill(BLUE)
    c.font = fnt(bold=True, color=WHITE, size=10)
    c.alignment = aln(h="center"); c.border = bdr("1E6AC2")
ws3.row_dimensions[2].height = 22

for ri, (demo, date, stories, sp, col) in enumerate(CALENDAR, 3):
    is_golive = "GO-LIVE" in demo
    is_final  = "FINAL" in demo
    bg = LIGHT_GREEN if is_golive else (LIGHT_AMB if is_final else (LIGHT_BLUE if ri%2==0 else WHITE))
    for ci, val in enumerate([demo, date, stories, sp], 1):
        c = ws3.cell(row=ri, column=ci)
        c.value = val; c.fill = fill(bg); c.border = bdr()
        c.alignment = aln(h="center" if ci in (1,2,4) else "left", wrap=True)
        c.font = fnt(bold=(is_golive or is_final or ci==1),
                     color=col if (is_golive or ci==1) else "000000", size=10)
    ws3.row_dimensions[ri].height = 22

tr3 = len(CALENDAR) + 3
ws3.merge_cells(f"A{tr3}:C{tr3}")
c = ws3.cell(row=tr3, column=1)
c.value = f"TOTAL — 267 Story Points  ·  {total_tasks} Individual Tasks  ·  6 Parallel Streams"
c.fill = fill(NAVY); c.font = fnt(bold=True, color=WHITE, size=10); c.alignment = aln(h="center")
ws3.cell(row=tr3, column=4).value = "267"
ws3.cell(row=tr3, column=4).fill = fill(NAVY)
ws3.cell(row=tr3, column=4).font = fnt(bold=True, color=WHITE, size=10)
ws3.cell(row=tr3, column=4).alignment = aln(h="center")

# ── Save ──────────────────────────────────────────────────────────────────────
OUT = r"C:\Sudeep\SEQATO Projects\TSG 360 EMI\TSG 360 EMI - Detailed Task List.xlsx"
wb.save(OUT)
print(f"Saved: {OUT}")
print(f"Total individual tasks: {total_tasks}")
print(f"Total stories: {len(STORIES_META)}")
