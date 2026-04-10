"""
TSG 360 EMI — Weekly Task List Generator
Generates: TSG 360 EMI - Weekly Task List Apr 10-25.xlsx

Two sheets:
  1. BA Tasks   — all BA Analysis work this week / next week
  2. Dev Tasks  — all Development + Int.Testing work this week / next week
"""

import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side

OUT = r"C:\Sudeep\SEQATO Projects\TSG 360 EMI\TSG 360 EMI - Weekly Task List Apr 10-25.xlsx"

# NOTE: 2-day delay — all work starts 10 Apr (today).
# Weekend 11-12 Apr used to catch up Sprint 0 + BA analysis for Week 1 stories.
# Net: Sprint 0 ends 14 Apr as planned. P1/P2 dev kickoff shifts to 13 Apr (Mon).
# AI-1 demo now lands on 07 May = FCA deadline day ⚠

# ── Colours ───────────────────────────────────────────────────────────────────
C_TITLE      = "1E3A5F"
C_SUBTITLE   = "2E6DA4"
C_HDR        = "1E6AC2"
C_P1_BG      = "C6EFCE";  C_P1_FG      = "276221"
C_P2_BG      = "FFEB9C";  C_P2_FG      = "9C5700"
C_P3_BG      = "DDEEFF";  C_P3_FG      = "1F497D"   # next-week P1 BA items
C_S0_BG      = "F2F2F2";  C_S0_FG      = "404040"
C_WARN_BG    = "FFC7CE";  C_WARN_FG    = "9C0006"   # finishes after 25 Apr
C_STORY_HDR  = "D9E8F5";  C_STORY_FG   = "0D3D6B"   # story group sub-header
C_WEEK_BG1   = "1E3A5F";  C_WEEK_BG2   = "2E6DA4"
WHITE = "FFFFFF";  GREY = "595959"

# ── Style helpers ─────────────────────────────────────────────────────────────
def solid(h):
    return PatternFill(fill_type="solid", fgColor=h)

def fnt(bold=False, color=GREY, size=9, italic=False):
    return Font(name="Calibri", bold=bold, color=color, size=size, italic=italic)

def aln(h="center", v="center", wrap=True):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)

def bdr(thin="BFBFBF", medium=None):
    s = Side(style="thin", color=thin)
    m = Side(style="medium", color=medium) if medium else s
    return Border(left=s, right=s, top=s, bottom=m)


# ── Column definitions (shared) ───────────────────────────────────────────────
# BA sheet columns
BA_COLS = [
    ("A", 5,  "#"),
    ("B", 11, "Story ID"),
    ("C", 30, "Story Name"),
    ("D", 9,  "Priority"),
    ("E", 16, "BA Assignee"),
    ("F", 11, "BA Start"),
    ("G", 11, "BA Complete"),
    ("H", 11, "TSG Sign-off"),
    ("I", 26, "BA Deliverable / Scope"),
    ("J", 14, "Depends On"),
    ("K", 10, "FCA Critical"),
    ("L", 13, "Status"),
]

# Dev sheet columns
DEV_COLS = [
    ("A", 5,  "#"),
    ("B", 11, "Story ID"),
    ("C", 30, "Story Name"),
    ("D", 9,  "Priority"),
    ("E", 18, "Dev Assignee"),
    ("F", 11, "Dev Start"),
    ("G", 11, "Dev Complete"),
    ("H", 11, "Int.Test End"),
    ("I", 11, "NFT End"),
    ("J", 11, "Demo Date"),
    ("K", 26, "Key Technical Deliverable"),
    ("L", 18, "Depends On"),
    ("M", 10, "FCA Critical"),
    ("N", 13, "Status"),
]


def setup_sheet(ws, col_defs):
    ws.sheet_view.showGridLines = False
    for letter, width, _ in col_defs:
        ws.column_dimensions[letter].width = width


def write_title(ws, n_cols, title, subtitle):
    """Rows 1-2: title block."""
    ws.row_dimensions[1].height = 26
    ws.row_dimensions[2].height = 16
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n_cols)
    c = ws.cell(row=1, column=1, value=title)
    c.fill = solid(C_TITLE); c.font = fnt(True, WHITE, 12)
    c.alignment = aln("center", "center", False)

    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n_cols)
    c = ws.cell(row=2, column=1, value=subtitle)
    c.fill = solid(C_SUBTITLE); c.font = fnt(False, WHITE, 8)
    c.alignment = aln("center", "center", False)


def write_header(ws, row, col_defs):
    """One-row column header."""
    ws.row_dimensions[row].height = 22
    ws.freeze_panes = ws.cell(row=row + 1, column=1)
    for col_idx, (_, _, label) in enumerate(col_defs, start=1):
        c = ws.cell(row=row, column=col_idx, value=label)
        c.fill = solid(C_HDR)
        c.font = fnt(True, WHITE, 9)
        c.alignment = aln("center", "center", True)
        c.border = bdr("0D4F9B")


def week_banner(ws, row, n_cols, text, bg):
    ws.row_dimensions[row].height = 18
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=n_cols)
    c = ws.cell(row=row, column=1, value=text)
    c.fill = solid(bg); c.font = fnt(True, WHITE, 10)
    c.alignment = aln("left", "center", False)


def data_row(ws, row, values, bg, fg, heights=32, col_defs=None, left_cols=None):
    """Write a data row. left_cols: list of col indices to left-align."""
    ws.row_dimensions[row].height = heights
    n = len(col_defs) if col_defs else len(values)
    left_cols = left_cols or []
    for col_idx, val in enumerate(values, start=1):
        c = ws.cell(row=row, column=col_idx, value=val)
        c.fill = solid(bg)
        c.font = fnt(bold=(col_idx in (2, 3)), color=fg, size=9)
        c.border = bdr()
        c.alignment = aln("left" if col_idx in left_cols else "center", "center", True)


def footnote(ws, row, n_cols, text, bg="FFF2CC", fg="7F6000"):
    ws.row_dimensions[row].height = 30
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=n_cols)
    c = ws.cell(row=row, column=1, value=text)
    c.fill = solid(bg); c.font = fnt(False, fg, 8, italic=True)
    c.alignment = aln("left", "center", True)


# ═══════════════════════════════════════════════════════════════════════════════
# DATA
# ═══════════════════════════════════════════════════════════════════════════════

# BA TASKS
# Fields: story_id, story_name, priority, assignee, ba_start, ba_end, tsg_signoff,
#         deliverable, depends_on, fca_critical, status, bg, fg
BA_TASKS = [
    # ── Week 1: BA starting TODAY 10 Apr, working weekend 11-12 Apr ──────────
    ("WEEK1_NOTE", None),

    ("SAF-1", "Safeguarding Balance Monitor + Breach Predictor",
     "P1 — FCA", "Business Analyst",
     "10 Apr", "12 Apr", "13 Apr",
     "BA story: coverage ratio rules, ARIMA breach prediction spec, SHAP output schema, "
     "FCA PS25/12 safeguarding requirements mapping, alert acknowledgement workflow. "
     "⚠ Working Sat 11 + Sun 12 Apr to meet 13 Apr sign-off deadline.",
     "S0-1 (Keycloak roles defined)", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("SAF-2", "Safeguarding Reconciliation Engine (Internal + External)",
     "P1 — FCA", "Business Analyst",
     "10 Apr", "12 Apr", "13 Apr",
     "BA story: internal EMI ledger vs e-wallet matching rules; external bank vs safeguarding "
     "reconciliation logic; PS25/12 T+1/T+3/T+5 aging bucket definitions; 06:00 UK SLA. "
     "⚠ Working weekend to meet 13 Apr sign-off deadline.",
     "S0-3 (Camel adapters)", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("REC-1", "Scheme Reconciliation — BACS & Faster Payments",
     "P1 — FCA", "Business Analyst",
     "10 Apr", "12 Apr", "13 Apr",
     "BA story: BACS/FPS file format specs; ≥99.5% auto-match threshold rules; "
     "suspense bucket aging; exception drill-down requirements; 06:00 UK output SLA. "
     "⚠ Working weekend to meet 13 Apr sign-off deadline.",
     "S0-3 (Camel SFTP adapter)", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("REC-2", "Scheme Reconciliation — CHAPS, SEPA & Card Schemes",
     "P1 — FCA", "Business Analyst",
     "10 Apr", "12 Apr", "13 Apr",
     "BA story: CHAPS/SEPA/Mastercard/Visa/Amex file format specs; "
     "cross-scheme dashboard rules; Transaction Explorer filter/search requirements. "
     "⚠ Working weekend to meet 13 Apr sign-off deadline.",
     "S0-3 (Camel adapters)", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("AI-1", "Wallet Detective — Graph Visualisation + Freeze/Escalate",
     "P2", "Business Analyst",
     "10 Apr", "12 Apr", "13 Apr",
     "BA story: GNN cluster graph UX wireframes; fraud indicator definitions "
     "(Circular Flow, Velocity, Micro-Splitting); Freeze API workflow; COMPLIANCE_OFFICER gate rules. "
     "⚠ Working weekend to meet 13 Apr sign-off deadline.",
     "S0-1 (Keycloak COMPLIANCE_OFFICER role)", "🟡 No",
     "Not Started", C_P2_BG, C_P2_FG),

    ("SAL-1", "Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics",
     "P2", "Business Analyst",
     "10 Apr", "12 Apr", "13 Apr",
     "BA story: Phase 1a scope — Revenue Opportunities UI (FX Hedging £12K/yr 78%, "
     "Multi-currency IBAN £8.5K/yr 65%), Campaign Launch workflow, Sales Dashboard KPIs. "
     "No AI dependency for Phase 1a. ⚠ Working weekend to meet 13 Apr sign-off deadline.",
     "None (Phase 1a independent)", "🟡 No",
     "Not Started", C_P2_BG, C_P2_FG),

    # ── Week 2: BA starting 14 Apr ────────────────────────────────────────────
    ("WEEK2_NOTE", None),

    ("AUD-1", "Safeguarding Summary + FCA Auto-fill",
     "P1 — FCA", "Business Analyst",
     "14 Apr", "16 Apr", "16 Apr",
     "BA story: FCA Monthly SCA Return 56-question form field mapping; "
     "Safeguarding Summary report template; PDF export layout; mock Kafka event schema. "
     "BA runs in parallel with SAF-1 dev week — templates ready before SAF-1 completes.",
     "SAF-1 BA signed off (13 Apr)", "🔴 YES — 7 May",
     "Not Started", C_P3_BG, C_P3_FG),

    ("AUD-2", "Resolution Pack Generator (Config / Data Upload)",
     "P1 — FCA", "Business Analyst",
     "14 Apr", "16 Apr", "16 Apr",
     "BA story: resolution pack document structure; config-driven institution parameters; "
     "Excel upload template schema; exit-plan PDF layout for administration/liquidation scenarios. "
     "No real-time data dependency — config file + Excel upload only.",
     "SAF-2 BA signed off (13 Apr)", "🔴 YES — 7 May",
     "Not Started", C_P3_BG, C_P3_FG),
]

# DEV TASKS
# Fields: story_id, story_name, priority, assignee, dev_start, dev_end, it_end,
#         nft_end, demo, deliverable, depends_on, fca_critical, status, bg, fg
DEV_TASKS = [
    # ── Week 1: Sprint 0 wrap-up (07-14 Apr) ─────────────────────────────────
    ("WEEK1_S0", None),

    ("S0-1", "RBAC / Keycloak Identity Framework",
     "Sprint 0", "Dev Lead",
     "10 Apr", "14 Apr", "14 Apr", "14 Apr", "14 Apr",
     "Keycloak IDP: 6 RBAC roles (SUPER_ADMIN, COMPLIANCE_OFFICER+MFA, ONBOARDING_OFFICER, "
     "OPERATIONS, READ_ONLY, SYSTEM_SERVICE); JWT RS256 15-min TTL; Kong gateway JWT validation; "
     "4-eyes approval enforcement in use-case layer",
     "None", "Low", "In Progress", C_S0_BG, C_S0_FG),

    ("S0-2", "SHAP Attribution Library & Schema",
     "Sprint 0", "Python Dev 1",
     "10 Apr", "14 Apr", "14 Apr", "14 Apr", "14 Apr",
     "Shared SHAP waterfall React component; SHAPExplainerPort interface; "
     "feature importance serialisation spec stored in audit_log; "
     "consistent attribution schema across all 7 AI models",
     "None", "Low", "In Progress", C_S0_BG, C_S0_FG),

    ("S0-3", "Apache Camel Inbound Adapter Framework",
     "Sprint 0", "Java Dev 3",
     "10 Apr", "14 Apr", "14 Apr", "14 Apr", "14 Apr",
     "4 adapter types: SFTP Batch (SHA-256 hash lock), REST/Webhook (idempotency key), "
     "JDBC Legacy (delta query), MQ (ActiveMQ/IBM MQ); all publish to batch.received; "
     "outbox pattern (Debezium CDC); schema failures → quarantine S3 + SIEM",
     "None", "Low", "In Progress", C_S0_BG, C_S0_FG),

    ("S0-4", "Hexagonal Domain Skeleton & PostgreSQL Schema Bootstrap",
     "Sprint 0", "Java Dev 1",
     "10 Apr", "14 Apr", "14 Apr", "14 Apr", "14 Apr",
     "6 aggregate roots; all port interfaces (zero infra imports in domain layer); "
     "Flyway baseline V1–V20+; audit_log INSERT-ONLY + SHA-256 hash chain; "
     "ArgoCD GitOps pipeline; K8s namespace topology; default-deny NetworkPolicies",
     "None", "Low", "In Progress", C_S0_BG, C_S0_FG),

    ("S0-5", "Infrastructure Architectural Configuration & Refinements",
     "Sprint 0", "DevOps Engineer",
     "10 Apr", "14 Apr", "14 Apr", "14 Apr", "14 Apr",
     "AWS eu-west-2: EKS cluster, ArgoCD + Helm CI/CD, Kong API Gateway, "
     "Keycloak realm bootstrap, Vault secrets, RDS PostgreSQL Multi-AZ, "
     "MSK Kafka cluster (3-broker KRaft), ElastiCache Redis cluster, "
     "S3 buckets, Prometheus + Grafana + Loki monitoring stack",
     "None", "Low", "In Progress", C_S0_BG, C_S0_FG),

    # ── Week 1: P1/P2 dev kickoff 10 Apr ─────────────────────────────────────
    ("WEEK1_DEV", None),

    ("SAF-1", "Safeguarding Balance Monitor + Breach Predictor",
     "P1 — FCA", "Java Dev 1 + React Dev",
     "13 Apr", "25 Apr", "28 Apr", "27 Apr", "01 May",
     "Hexagonal: CalculateCoverageUseCase, PredictBreachUseCase; "
     "Kafka OUT: safeguarding.breach.predicted / safeguarding.shortfall.detected; "
     "ARIMA ML via MLflow STAGING→SHADOW→PROD; SHAP on every output; "
     "Redis ForecastCachePort; coverage ratio UI; 24h hour-by-hour prediction with confidence bands",
     "S0-1 ✓ (14 Apr)  S0-2 ✓  S0-4 ✓  BA sign-off 13 Apr", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("SAF-2", "Safeguarding Reconciliation Engine (Internal + External)",
     "P1 — FCA", "Java Dev 2",
     "13 Apr", "24 Apr", "27 Apr", "26 Apr", "30 Apr",
     "Hexagonal: ProcessBatchUseCase, MatchTransactionUseCase; "
     "Kafka IN: batch.received; Kafka OUT: reconciliation.completed; "
     "WebSocket progress (5s intervals); immutable ReconciliationRun aggregate; "
     "PS25/12 T+1/T+3/T+5 aging; 06:00 UK output SLA",
     "S0-3 ✓ (14 Apr)  S0-4 ✓  BA sign-off 13 Apr", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("REC-1", "Scheme Reconciliation — BACS & Faster Payments",
     "P1 — FCA", "Java Dev 3",
     "13 Apr", "24 Apr", "27 Apr", "26 Apr", "30 Apr",
     "Hexagonal: ProcessBatchUseCase + BACS/FPS parsers plugged into S0-3 framework; "
     "Kafka IN: batch.received; Kafka OUT: reconciliation.completed; "
     "fuzzy Levenshtein matching (fallback: exact if <70% confidence); "
     "≥99.5% auto-match threshold; suspense bucket; 06:00 UK SLA",
     "S0-3 ✓ (14 Apr)  S0-4 ✓  BA sign-off 13 Apr", "🔴 YES — 7 May",
     "Not Started", C_P1_BG, C_P1_FG),

    ("REC-2", "Scheme Reconciliation — CHAPS, SEPA & Card Schemes",
     "P1 — FCA", "Java Dev 4",
     "13 Apr", "30 Apr", "02 May", "02 May", "04 May",
     "Hexagonal: CHAPS/SEPA/Mastercard/Visa/Amex parser plug-ins into S0-3 framework; "
     "cross-scheme dashboard (green ≥99.5%, amber 98–99.5%, red <98%); "
     "Transaction Explorer (filter, search, export); parallel with REC-1 (Stream C)",
     "S0-3 ✓ (14 Apr)  S0-4 ✓  BA sign-off 13 Apr", "🔴 YES — 7 May",
     "Not Started", C_WARN_BG, C_WARN_FG),

    ("AI-1", "Wallet Detective — Graph Visualisation + Freeze/Escalate",
     "P2", "Python Dev 1 + Python Dev 2",
     "13 Apr", "01 May", "04 May", "03 May", "07 May",
     "Hexagonal: ClusterWalletsUseCase, FreezeWalletUseCase, ScoreWalletRiskUseCase; "
     "Kafka IN: batch.received; Kafka OUT: wallet.cluster.detected; "
     "GNN model via MLflow; SHAP on cluster confidence; Redis risk score cache (<10ms); "
     "POST /api/v1/wallets/{id}/freeze (COMPLIANCE_OFFICER, audit-logged); Kong tier: Gold+. "
     "⚠⚠ DEMO DATE = 07 MAY = FCA DEADLINE DAY. Zero tolerance for slippage.",
     "S0-1 ✓ (14 Apr)  S0-2 ✓  S0-4 ✓  BA sign-off 13 Apr", "🟡 No (P2)",
     "Not Started", C_WARN_BG, C_WARN_FG),

    ("SAL-1", "Upsell / Cross-sell Engine + Campaign Launch + Sales Analytics",
     "P2", "React Dev + Node Dev",
     "13 Apr", "25 Apr", "28 Apr", "27 Apr", "01 May",
     "Phase 1a (no AI): Revenue Opportunities UI (FX Hedging £12K/yr 78%, Multi-currency IBAN £8.5K/yr 65%); "
     "Campaign Launch configurable workflow; Sales Analytics Dashboard; "
     "ALS Collaborative Filtering via MLflow (Phase 1b — after AI-3); Kong tier: Platinum only",
     "S0-1 ✓ (14 Apr)  S0-4 ✓  BA sign-off 13 Apr", "🟡 No",
     "Not Started", C_P2_BG, C_P2_FG),

    # ── Week 2: Dev starts 17 Apr (after BA 14-16 Apr) ───────────────────────
    ("WEEK2_DEV", None),

    ("AUD-1", "Safeguarding Summary + FCA Auto-fill",
     "P1 — FCA", "Java Dev 1",
     "17 Apr", "24 Apr", "28 Apr", "28 Apr", "30 Apr",
     "Hexagonal: AuditLogQueryPort, FcaReturnPort; "
     "Kafka IN: safeguarding.breach.predicted / safeguarding.shortfall.detected; "
     "audit_log SHA-256 hash chain 7-year FCA retention; "
     "GET /api/v1/safeguarding/returns/generate (<2s, COMPLIANCE_OFFICER); "
     "mock Kafka events days 1–4, real SAF-1 events from 22 Apr; "
     "FCA Monthly SCA Return (56-question Smart Auto-Populate); PDF export",
     "AUD-1 BA signed off (16 Apr)  |  SAF-1 Kafka schema locked (22 Apr)", "🔴 YES — 7 May",
     "Not Started", C_P3_BG, C_P3_FG),

    ("AUD-2", "Resolution Pack Generator (Config / Data Upload)",
     "P1 — FCA", "Java Dev 2",
     "17 Apr", "22 Apr", "24 Apr", "24 Apr", "28 Apr",
     "Hexagonal: ResolutionPackPort; "
     "Outbound: AuditLogRepositoryPort (INSERT-ONLY), PdfGeneratorPort; "
     "config-driven institution parameters + Excel data upload; "
     "exit-plan PDF for administration/liquidation; no SAF-2 real-time API needed at dev time",
     "AUD-2 BA signed off (16 Apr)", "🔴 YES — 7 May",
     "Not Started", C_P3_BG, C_P3_FG),
]


# ═══════════════════════════════════════════════════════════════════════════════
# BUILD WORKBOOK
# ═══════════════════════════════════════════════════════════════════════════════
wb = openpyxl.Workbook()

# ── Sheet 1: BA Tasks ─────────────────────────────────────────────────────────
ws_ba = wb.active
ws_ba.title = "BA Tasks"
setup_sheet(ws_ba, BA_COLS)
n_ba = len(BA_COLS)

write_title(ws_ba, n_ba,
    "TSG 360 EMI  —  Business Analyst Tasks  |  10 Apr – 25 Apr 2026",
    "FCA PS25/12 Go-Live: 7 May 2026   |   Today: 10 April 2026   |   "
    "⚠ 2-day delay — all work starting TODAY. Weekend 11-12 Apr committed for BA analysis (Week 1 stories). "
    "TSG sign-offs by 13 Apr (Mon). Week 2 BA starts 14 Apr as planned.")
write_header(ws_ba, 3, BA_COLS)

left_ba = [3, 9]   # Story Name, Deliverable — left-aligned
cur = 4
task_n = 0

for item in BA_TASKS:
    if item[1] is None:
        label = item[0]
        if label == "WEEK1_NOTE":
            week_banner(ws_ba, cur, n_ba,
                "WEEK 1  —  10 Apr (Fri TODAY) + Weekend 11-12 Apr  |  "
                "BA Analysis starts TODAY — TSG sign-off required by EOD Monday 13 Apr",
                C_WEEK_BG1)
        elif label == "WEEK2_NOTE":
            cur += 1
            week_banner(ws_ba, cur, n_ba,
                "WEEK 2  —  14 Apr (Mon) – 16 Apr (Wed)  |  BA Analysis starts Monday 14 Apr as planned  |  Sign-off 16 Apr",
                C_WEEK_BG2)
        cur += 1
        continue

    task_n += 1
    (sid, sname, pri, assignee, ba_s, ba_e, tsg_off,
     deliv, dep_on, fca, status, bg, fg) = item

    data_row(ws_ba, cur,
             [task_n, sid, sname, pri, assignee, ba_s, ba_e, tsg_off,
              deliv, dep_on, fca, status],
             bg, fg, heights=38, col_defs=BA_COLS, left_cols=left_ba)
    cur += 1

cur += 1
footnote(ws_ba, cur, n_ba,
    "⚠ WEEKEND COMMITMENT (Sat 11 Apr + Sun 12 Apr): BA team must complete all 6 Week 1 stories over the weekend. "
    "TSG sign-offs required by EOD Monday 13 Apr. Dev team cannot kick off P1/P2 stories on 13 Apr without signed BA stories. "
    "This is the critical path gate — 2-day delay absorbed by weekend work.")
cur += 1
footnote(ws_ba, cur, n_ba,
    "Week 2 BA (AUD-1 + AUD-2) starts Mon 14 Apr as planned — no change. "
    "Must complete and get TSG sign-off by Wed 16 Apr. Dev kickoff is Thu 17 Apr. "
    "Any slip on AUD-1 BA directly delays the FCA 7 May deadline.",
    "EDEDED", "404040")


# ── Sheet 2: Dev Tasks ────────────────────────────────────────────────────────
ws_dev = wb.create_sheet("Dev Tasks")
setup_sheet(ws_dev, DEV_COLS)
n_dev = len(DEV_COLS)

write_title(ws_dev, n_dev,
    "TSG 360 EMI  —  Developer Tasks  |  10 Apr – 25 Apr 2026",
    "FCA PS25/12 Go-Live: 7 May 2026   |   Today: 10 April 2026   |   "
    "⚠ 2-day delay — Sprint 0 starts TODAY, weekend 11-12 Apr committed, sign-off 14 Apr. "
    "P1/P2 dev kickoff 13 Apr (Mon). ⚠ AI-1 demo now 07 May = FCA deadline day — CRITICAL RISK.")
write_header(ws_dev, 3, DEV_COLS)

left_dev = [3, 11, 12]   # Story Name, Deliverable, Depends On
cur = 4
task_n = 0

for item in DEV_TASKS:
    if item[1] is None:
        label = item[0]
        if label == "WEEK1_S0":
            week_banner(ws_dev, cur, n_dev,
                "SPRINT 0  —  Dev Start: 10 Apr (TODAY, Fri)  |  Working weekend 11-12 Apr  |  "
                "Dev Complete: 14 Apr (Tue)  |  Sign-off review: EOD 14 Apr — gate for ALL P1/P2 stories",
                C_WEEK_BG1)
        elif label == "WEEK1_DEV":
            cur += 1
            week_banner(ws_dev, cur, n_dev,
                "WEEK 1 → 2  —  P1 / P2 Dev Kickoff: 13 Apr 2026 (Mon)  |  "
                "Requires BA sign-offs by 13 Apr  +  Sprint 0 sign-off 14 Apr  |  6 parallel streams",
                "2E6DA4")
        elif label == "WEEK2_DEV":
            cur += 1
            week_banner(ws_dev, cur, n_dev,
                "WEEK 2  —  Dev Start: 17 Apr 2026  |  "
                "AUD-1 + AUD-2 dev begins after BA sign-off on 16 Apr",
                "3A7BD5")
        cur += 1
        continue

    task_n += 1
    (sid, sname, pri, assignee, dev_s, dev_e, it_e, nft_e, demo,
     deliv, dep_on, fca, status, bg, fg) = item

    data_row(ws_dev, cur,
             [task_n, sid, sname, pri, assignee, dev_s, dev_e, it_e,
              nft_e, demo, deliv, dep_on, fca, status],
             bg, fg, heights=42, col_defs=DEV_COLS, left_cols=left_dev)
    cur += 1

cur += 1
footnote(ws_dev, cur, n_dev,
    "⚠ REC-2 (Dev complete 30 Apr) and AI-1 (Dev complete 01 May, DEMO 07 May = FCA DEADLINE DAY) — "
    "both start week of 13 Apr but finish after 25 Apr. Raise in daily standups. "
    "Any slippage on AI-1 directly risks the 7 May FCA deadline.")
cur += 1
footnote(ws_dev, cur, n_dev,
    "Weekend commitment (Sat 11 Apr + Sun 12 Apr): Dev team on Sprint 0, BA team on Week 1 BA analysis. "
    "Sprint 0 sign-off gate EOD 14 Apr: S0-1 RBAC ✓  S0-2 SHAP ✓  S0-3 Camel ✓  S0-4 Domain ✓  S0-5 Infra ✓ "
    "— no P1/P2 feature dev can be demo-ready without Sprint 0 foundations complete.",
    "EDEDED", "404040")


# ── Save ─────────────────────────────────────────────────────────────────────
wb.save(OUT)
print(f"Saved: {OUT}")
