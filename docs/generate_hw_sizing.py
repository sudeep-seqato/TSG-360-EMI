"""
TSG 360 EMI — Hardware Sizing & Cost Estimation
Generates: Review Meeting/TSG 360 EMI - Hardware Sizing & Cost Estimation.docx
Cloud: AWS (eu-west-2, London region)
Based on: TSG 360 EMI - Solution Architecture & Technical Design.docx
"""

import sys
sys.stdout.reconfigure(encoding='utf-8')

import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

# ── Colours ─────────────────────────────────────────────────────────────────
C_HDR_BG    = "1E6AC2"   # Blue header
C_HDR_FG    = "FFFFFF"
C_ROW_ALT   = "EEF3FB"   # Light blue alternate row
C_CRITICAL  = "C0392B"   # Red for critical
C_WARN      = "E67E22"   # Orange for warnings
C_GREEN     = "27AE60"   # Green for good
C_GOLD      = "F39C12"   # Gold/amber
C_SECTION   = "1A3A5C"   # Dark navy for section headings
C_SILVER    = "7F8C8D"   # Silver tier
C_GOLD_TIER = "D4A017"   # Gold tier
C_PLAT      = "8E44AD"   # Platinum tier
C_WHITE     = "FFFFFF"
C_DARK      = "2C3E50"

OUT = r"C:\Sudeep\SEQATO Projects\TSG 360 EMI\Review Meeting\TSG 360 EMI - Hardware Sizing & Cost Estimation.docx"

doc = Document()

# ── Page margins ─────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin   = Inches(0.9)
    section.right_margin  = Inches(0.9)

# ── Helpers ──────────────────────────────────────────────────────────────────

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        if val:
            el = OxmlElement(f'w:{side}')
            el.set(qn('w:val'), val.get('val', 'single'))
            el.set(qn('w:sz'), str(val.get('sz', 4)))
            el.set(qn('w:color'), val.get('color', '000000'))
            tcBorders.append(el)
    tcPr.append(tcBorders)

def para_fmt(para, size=10, bold=False, color=None, align=None, italic=False, space_before=0, space_after=4):
    para.paragraph_format.space_before = Pt(space_before)
    para.paragraph_format.space_after  = Pt(space_after)
    if align:
        para.alignment = align
    for run in para.runs:
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.italic = italic
        if color:
            run.font.color.rgb = RGBColor.from_string(color)

def title_block():
    p = doc.add_paragraph()
    run = p.add_run("TSG 360 EMI Platform")
    run.font.size = Pt(22)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string(C_SECTION)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(2)

    p2 = doc.add_paragraph()
    r2 = p2.add_run("Hardware Sizing & Cloud Cost Estimation")
    r2.font.size = Pt(16)
    r2.font.bold = True
    r2.font.color.rgb = RGBColor.from_string(C_HDR_BG)
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(2)

    p3 = doc.add_paragraph()
    r3 = p3.add_run("AWS (eu-west-2, London)  ·  Silver / Gold / Platinum Tiers  ·  April 2026")
    r3.font.size = Pt(10)
    r3.font.italic = True
    r3.font.color.rgb = RGBColor.from_string("666666")
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.paragraph_format.space_after = Pt(12)

def section_heading(text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after  = Pt(4)
    run = p.add_run(text)
    run.font.bold = True
    if level == 1:
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor.from_string(C_SECTION)
    else:
        run.font.size = Pt(11)
        run.font.color.rgb = RGBColor.from_string(C_HDR_BG)

def sub_heading(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(3)
    run = p.add_run(text)
    run.font.bold = True
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor.from_string(C_DARK)

def body(text, indent=False):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(3)
    run = p.add_run(text)
    run.font.size = Pt(9.5)
    run.font.color.rgb = RGBColor.from_string(C_DARK)
    return p

def bullet(text, level=1):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent  = Inches(0.2 * level)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(2)
    run = p.add_run(text)
    run.font.size = Pt(9.5)

def note_box(text, color=C_ROW_ALT, label="NOTE"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.style = 'Table Grid'
    cell = tbl.rows[0].cells[0]
    set_cell_bg(cell, color)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after  = Pt(3)
    r1 = p.add_run(f"{label}: ")
    r1.font.bold = True
    r1.font.size = Pt(9)
    r1.font.color.rgb = RGBColor.from_string(C_DARK)
    r2 = p.add_run(text)
    r2.font.size = Pt(9)
    r2.font.color.rgb = RGBColor.from_string(C_DARK)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

def make_table(headers, rows, col_widths=None, alt_rows=True, hdr_color=C_HDR_BG):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = 'Table Grid'

    # Header row
    hdr_row = tbl.rows[0]
    for ci, h in enumerate(headers):
        cell = hdr_row.cells[ci]
        set_cell_bg(cell, hdr_color)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after  = Pt(2)
        run = p.add_run(h)
        run.font.bold  = True
        run.font.size  = Pt(8.5)
        run.font.color.rgb = RGBColor.from_string(C_HDR_FG)

    # Data rows
    for ri, row_data in enumerate(rows):
        tr = tbl.rows[ri + 1]
        bg = C_ROW_ALT if (alt_rows and ri % 2 == 0) else C_WHITE
        for ci, val in enumerate(row_data):
            cell = tr.cells[ci]
            set_cell_bg(cell, bg)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after  = Pt(1)
            # Special colour coding
            s = str(val)
            run = p.add_run(s)
            run.font.size = Pt(8.5)
            run.font.color.rgb = RGBColor.from_string(C_DARK)

    # Column widths
    if col_widths:
        for ci, w in enumerate(col_widths):
            for row in tbl.rows:
                row.cells[ci].width = Inches(w)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return tbl


def tier_badge(text, color):
    """Inline tier label helper — returns a run text"""
    return f"[{text}]"


def spacer(pts=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(pts)


def divider():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)
    run = p.add_run("─" * 90)
    run.font.size = Pt(7)
    run.font.color.rgb = RGBColor.from_string("CCCCCC")


# ════════════════════════════════════════════════════════════════════════════
# DOCUMENT BODY
# ════════════════════════════════════════════════════════════════════════════

title_block()

# ────────────────────────────────────────────────────────────────────────────
section_heading("SECTION 1 — Assumptions & Pricing Basis")
# ────────────────────────────────────────────────────────────────────────────

sub_heading("1.1 Cloud Provider & Region")
body("All estimates use AWS (Amazon Web Services), eu-west-2 (London) region — selected to satisfy UK FCA data residency requirements for PS25/12 compliance. All prices are on-demand rates as of Q1 2026 unless stated otherwise.")

note_box(
    "A 1-year Reserved Instance commitment typically reduces EC2 and RDS costs by 30–40%. "
    "Savings Plans reduce MSK and ElastiCache by 20–30%. Cost tables show on-demand (High), "
    "1-year reserved (Mid), and reserved + right-sizing (Low) ranges.",
    label="SAVINGS OPPORTUNITY"
)

sub_heading("1.2 AWS Service Selection")
make_table(
    ["Architecture Component", "AWS Service Used", "Why Managed"],
    [
        ["Kubernetes cluster", "Amazon EKS (worker nodes = EC2)", "Managed control plane; node groups per namespace as per architecture"],
        ["PostgreSQL 16 (primary + 2 replicas)", "Amazon RDS for PostgreSQL Multi-AZ", "Managed failover <60 s; automated backups every 15 min (RPO spec); Multi-AZ HA"],
        ["Apache Kafka 3.6 (3 brokers)", "Amazon MSK (Managed Streaming for Kafka)", "Managed broker replacement; automatic partition rebalance; CloudWatch integration"],
        ["Redis 7 (distributed cache)", "Amazon ElastiCache for Redis (cluster mode)", "Managed cluster-mode Redis with 3-node HA; automatic failover"],
        ["Object Storage (MinIO → S3)", "Amazon S3 + S3 Glacier", "S3 = hot/warm object storage; Glacier = cold archive for 5–7 year retention tier"],
        ["Kong API Gateway", "Self-hosted in EKS (infra namespace)", "Kong does not have a native managed AWS service; deployed as K8s pods"],
        ["Keycloak 24 (IdP)", "Self-hosted in EKS (infra namespace)", "No AWS-native Keycloak; Cognito not used (Keycloak required for RBAC spec)"],
        ["HashiCorp Vault 1.15", "Self-hosted in EKS OR AWS Secrets Manager", "Vault in K8s for full feature set; Secrets Manager as lightweight alternative"],
        ["Observability (Prometheus/Grafana/OTel/Fluent Bit)", "Self-hosted in EKS (infra namespace)", "Self-managed stack as specified in architecture; Grafana Cloud optional add-on"],
        ["Cloudflare WAF + DDoS", "Cloudflare (SaaS — not AWS)", "Architecture specifies Cloudflare with 10 Gbps scrubbing; AWS Shield + WAF as fallback"],
        ["NGINX Ingress Controller", "Self-hosted in EKS + AWS ALB", "NGINX pod terminates TLS; ALB routes to NGINX"],
    ],
    col_widths=[2.0, 2.0, 3.2],
    hdr_color=C_SECTION
)

sub_heading("1.3 Key Architecture Assumptions for Sizing")
make_table(
    ["Assumption", "Value / Basis", "Source"],
    [
        ["Pod deployment model", "Per-namespace node groups; no shared tenancy", "Architecture §10.1, §14 ADR-2"],
        ["Blue-Green deployment buffer", "+50% node capacity reserved in Silver/Gold INFRA node group during deployment", "Architecture §10.2; 60-second rollback"],
        ["HPA minimum replicas", "2 replicas per service (HA baseline)", "Architecture §13.1 HPA table"],
        ["HPA maximum replicas", "Varies: safeguarding 10, reconciliation 8, wallet-detective 8, others 4–6", "Architecture §13.1 HPA table"],
        ["HPA trigger", "CPU 70% (application pods); message queue depth (notification-svc); WebSocket connections (intelligence-hub)", "Architecture §13.1"],
        ["PostgreSQL connection pooling", "PgBouncer max 500 connections; HikariCP max 10 per pod", "Architecture §7.4 DB Rule 5; §13.2"],
        ["Kafka", "11 topics + 11 DLQs = 22 topics; 6 partitions per topic; replication factor 3; LZ4 compression", "Architecture §5.2"],
        ["Audit log hot tier", "PostgreSQL 2 years; then S3 warm 3 years; then Glacier cold 2 years", "Architecture §7.4 DB Rule 6; §13.5"],
        ["Storage growth baseline", "~50 GB/year hot at 1M transactions/month; ~20 GB/year object storage", "Architecture §13.5 storage projection"],
        ["AI inference", "CPU-only; no GPU nodes required", "Architecture §6.3, §6.5"],
        ["Batch file sizes", "Up to 500 MB per file (architecture spec); up to 2 GB supported with chunked streaming", "Architecture §18.1 edge cases"],
        ["Reconciliation window", "04:30–06:00 UK; completion SLA 06:00", "Architecture §15.1 scenario"],
        ["Network latency SLA", "p99 ≤ 200 ms REST; Kong rate limit 1,000 req/min standard, 5,000 enterprise", "Architecture §12 NFR; §9.2 Kong"],
        ["Availability SLA", "99.95% platform uptime", "Architecture §12 NFR"],
        ["Audit retention", "7 years minimum (FCA PS25/12 requirement)", "Architecture §7.4; §12 NFR"],
        ["Per-client isolated deployment", "One full EKS cluster per EMI client; no multi-tenancy", "Architecture §14 ADR-2, §10.7"],
    ],
    col_widths=[2.3, 2.8, 2.1],
    hdr_color=C_SECTION
)

sub_heading("1.4 AWS Pricing Reference (eu-west-2, On-Demand, April 2026)")
make_table(
    ["Service", "Instance / SKU", "vCPU", "RAM", "$/hr", "$/month (730 hr)"],
    [
        ["EC2 (K8s workers)", "m5.large",    "2",  "8 GB",  "$0.107", "$78"],
        ["EC2 (K8s workers)", "m5.xlarge",   "4",  "16 GB", "$0.214", "$156"],
        ["EC2 (K8s workers)", "m5.2xlarge",  "8",  "32 GB", "$0.428", "$312"],
        ["EC2 (K8s workers)", "m5.4xlarge",  "16", "64 GB", "$0.856", "$625"],
        ["EC2 (compute opt)", "c5.2xlarge",  "8",  "16 GB", "$0.384", "$280"],
        ["RDS PostgreSQL Multi-AZ", "db.m5.large",   "2",  "8 GB",  "$0.228", "$166"],
        ["RDS PostgreSQL Multi-AZ", "db.m5.xlarge",  "4",  "16 GB", "$0.456", "$333"],
        ["RDS PostgreSQL Multi-AZ", "db.m5.2xlarge", "8",  "32 GB", "$0.912", "$666"],
        ["RDS PostgreSQL Multi-AZ", "db.r5.2xlarge", "8",  "64 GB", "$1.248", "$911"],
        ["RDS Read Replica",        "db.m5.large",   "2",  "8 GB",  "$0.114", "$83"],
        ["RDS Read Replica",        "db.m5.xlarge",  "4",  "16 GB", "$0.228", "$166"],
        ["MSK Kafka (per broker)",  "kafka.m5.large",  "2", "8 GB", "$0.238", "$174"],
        ["MSK Kafka (per broker)",  "kafka.m5.xlarge", "4", "16 GB","$0.476", "$347"],
        ["MSK Kafka (per broker)",  "kafka.m5.2xlarge","8","32 GB", "$0.952", "$695"],
        ["ElastiCache Redis (node)", "cache.m5.large",  "2", "6 GB", "$0.190", "$139"],
        ["ElastiCache Redis (node)", "cache.m5.xlarge", "4","12 GB","$0.380", "$277"],
        ["ElastiCache Redis (node)", "cache.r6g.large", "2","13 GB","$0.182", "$133"],
        ["EKS Control Plane",        "—",              "—", "—",    "$0.10",  "$73"],
        ["EBS gp3",                  "per GB",         "—", "—",    "—",      "$0.08/GB"],
        ["S3 Standard",              "per GB",         "—", "—",    "—",      "$0.023/GB"],
        ["S3 Glacier Instant",       "per GB",         "—", "—",    "—",      "$0.004/GB"],
        ["Data Transfer (outbound)", "per GB",         "—", "—",    "—",      "$0.09/GB"],
        ["ALB",                      "base",           "—", "—",    "$0.008", "~$25 base"],
        ["NAT Gateway",              "base",           "—", "—",    "$0.045", "~$33 base"],
    ],
    col_widths=[2.0, 1.6, 0.7, 0.8, 0.7, 1.4],
    hdr_color=C_SECTION
)

# ────────────────────────────────────────────────────────────────────────────
section_heading("SECTION 2 — Customer Profile Definitions")
# ────────────────────────────────────────────────────────────────────────────

body("Four customer profiles are defined based on transaction volume, operational complexity, and commercial tier. Each profile maps to a specific tier (Silver / Gold / Platinum) and shapes all sizing decisions in Sections 3–5.")

make_table(
    ["Profile", "Label", "Daily Txns", "Monthly Txns", "Peak TPS", "Batch File / Day", "Data Vol / Day", "Concurrent Users", "Tier"],
    [
        ["P1", "Small EMI",      "50,000",       "1.5M",   "5–10 TPS",    "~50 MB",   "~2.5 GB",   "10–25",   "Silver"],
        ["P2", "Medium EMI",     "250,000",      "7.5M",   "30–50 TPS",   "~250 MB",  "~12 GB",    "50–100",  "Gold"],
        ["P3", "Large EMI",      "1,000,000",    "30M",    "150–200 TPS", "~1 GB",    "~50 GB",    "200–400", "Platinum"],
        ["P4", "Enterprise EMI", "5,000,000+",   "150M+",  "600–1,000 TPS","~5 GB",   "~250 GB",   "500–1,000","Platinum"],
    ],
    col_widths=[0.5, 1.2, 1.0, 1.0, 1.0, 1.1, 0.9, 1.2, 0.9],
    hdr_color=C_SECTION
)

sub_heading("Profile Notes")
make_table(
    ["Profile", "Scaling Characteristics", "Critical Workload Windows", "Key Bottleneck Risks"],
    [
        ["P1 — Small",
         "Near-minimum replicas throughout. HPA rarely triggers. Single SFTP scheme.",
         "04:30–06:00 UK: batch reconciliation window. File ~50 MB; ~50K txns matched in <15 min.",
         "Kafka under-partitioned if sudden volume spike; Redis cache miss on FX rate refresh."],
        ["P2 — Medium",
         "HPA triggers on reconciliation peaks (CPU 70%+). wallet-detective Louvain re-clustering is CPU spike.",
         "04:30–06:00: reconciliation + KYC callbacks may overlap. wallet-detective nightly clustering ~02:00.",
         "reconciliation-svc CPU contention during 250 MB file parse. onboarding KYC fan-out bursts."],
        ["P3 — Large",
         "All services scale. AI pods (wallet-detective, merchant-risk) may reach ceiling. MLflow in use.",
         "Reconciliation 1 GB file; ~1M txns → 04:30–05:55. AI batch inference 02:00–04:00. Concurrent.",
         "wallet-detective at 8-replica HPA ceiling with 1M daily txns. PostgreSQL hot-tier growth ~500 GB/yr."],
        ["P4 — Enterprise",
         "Maximum HPA on all services. Kafka partition expansion required. 3rd DB read replica recommended.",
         "5 GB batch may need splitting across schemes. reconciliation + merchant-risk + churn inference overlap.",
         "Kafka consumer lag during peak. RDS primary CPU spike. wallet-detective may need Louvain partitioning."],
    ],
    col_widths=[1.1, 2.5, 2.5, 2.1],
    hdr_color=C_HDR_BG
)

# ────────────────────────────────────────────────────────────────────────────
section_heading("SECTION 3 — Infrastructure Sizing Per Profile")
# ────────────────────────────────────────────────────────────────────────────

body("Each profile below shows the complete Kubernetes cluster layout, pod distribution, managed service sizing, and storage calculation. All profiles follow the architecture's 4-namespace topology: infra / silver / gold / platinum.")

# ════════════════════════════════════
sub_heading("Profile P1 — Small EMI (Silver Tier)")
# ════════════════════════════════════

body("50K daily transactions · 1.5M/month · Peak TPS: 5–10 · Batch: ~50 MB · Users: 25 · 99.95% SLA")

make_table(
    ["Node Group", "Node Count", "Instance Type", "vCPU/Node", "RAM/Node", "Total vCPU", "Total RAM", "AZs", "Purpose"],
    [
        ["infra",     "3", "m5.xlarge",  "4",  "16 GB", "12",  "48 GB",  "3 (1 per AZ)", "Kong, Keycloak, Vault, Prometheus, Grafana, OTel, Fluent Bit"],
        ["silver",    "3", "m5.large",   "2",  "8 GB",  "6",   "24 GB",  "3 (1 per AZ)", "safeguarding-svc, reconciliation-svc, audit-svc, governance-svc, camel-adapters, notification-svc"],
        ["TOTAL",     "6", "—",          "—",  "—",     "18",  "72 GB",  "—",            "Usable after 20% K8s overhead: ~14 vCPU, ~58 GB"],
    ],
    col_widths=[1.0, 0.8, 1.0, 0.8, 0.8, 0.9, 0.9, 1.2, 2.0],
    hdr_color=C_HDR_BG
)

make_table(
    ["Service", "Tech", "Baseline Replicas", "HPA Max", "CPU/Pod", "RAM/Pod", "Notes"],
    [
        ["safeguarding-svc + ARIMA sidecar", "Java 17 + Python sidecar", "2", "10", "1 vCPU", "2 GB + 1 GB sidecar", "ARIMA time-series runs in co-located Python sidecar; localhost REST"],
        ["reconciliation-svc", "Java 17 / Spring Boot 3", "2", "8", "1 vCPU", "2 GB", "CPU spikes during 50 MB batch parse; HPA triggers at 70%"],
        ["audit-svc", "Java 17 / Spring Boot 3", "2", "6", "0.5 vCPU", "1 GB", "INSERT-ONLY write workload; 7-year retention governed by Flyway"],
        ["governance-svc", "Java 17 / Spring Boot 3", "2", "4", "0.5 vCPU", "1 GB", "FX rate fetch every 15 min via Camel; monthly FCA return generation"],
        ["camel-adapters", "Apache Camel 4.4 / Java", "2", "6", "0.5 vCPU", "1.5 GB", "SFTP polling; file hash check; Avro normalisation"],
        ["notification-svc", "Node.js 20 / TypeScript", "2", "6", "0.25 vCPU", "0.5 GB", "HPA on Kafka message queue depth; email/SMS dispatch only"],
        ["Kong Gateway", "Kong 3.6", "2", "4", "0.5 vCPU", "1 GB", "mTLS; JWT; rate limit 1,000 req/min; in infra namespace"],
        ["Keycloak 24", "Java", "2", "2", "1 vCPU", "2 GB", "OAuth2/OIDC; RBAC for 8 roles; 15-min session TTL"],
        ["Vault 1.15 (Raft)", "Go", "3", "3", "0.25 vCPU", "0.5 GB", "3-node Raft HA; dynamic DB credentials; 24h rotation"],
        ["Prometheus + Alertmanager", "Go", "2", "2", "0.5 vCPU", "2 GB", "Metrics scrape; PagerDuty P1/P2 alerts"],
        ["Grafana", "Go", "1", "1", "0.25 vCPU", "0.5 GB", "SLA dashboard; Kafka topic health; PostgreSQL replication lag"],
        ["OTel Collector + Fluent Bit", "Go", "1+DS", "—", "0.25 vCPU", "0.5 GB", "Distributed tracing (W3C TraceContext); structured JSON log shipping"],
    ],
    col_widths=[1.9, 1.7, 1.0, 0.7, 0.7, 1.3, 1.9],
    hdr_color="2C5F8A"
)

make_table(
    ["Managed Service", "AWS SKU", "Spec", "HA Config", "Monthly Cost"],
    [
        ["PostgreSQL 16 Primary", "RDS db.m5.large Multi-AZ", "2 vCPU, 8 GB RAM, 200 GB gp3", "Multi-AZ automatic failover; 15-min backup", "$166 (instance) + $16 (storage) = $182"],
        ["PostgreSQL Read Replica ×2", "RDS db.t3.medium ×2", "2 vCPU, 4 GB RAM, 100 GB gp3 each", "2 read replicas; PgBouncer 500 max conns", "2 × $53 + 2 × $8 = $122"],
        ["Kafka 3.6 — 3 brokers", "MSK kafka.m5.large ×3", "2 vCPU, 8 GB per broker; 300 GB EBS each", "1 broker per AZ; RF=3; min ISR=2", "3 × $174 + $30 (storage) = $552"],
        ["Redis 7 — 3-node cluster", "ElastiCache cache.m5.large ×3", "2 vCPU, 6 GB per node", "3-node cluster-mode; auto failover", "3 × $139 = $417"],
        ["Object Storage", "Amazon S3 Standard", "Year 1 avg ~50 GB; growing ~20 GB/yr", "11 nines durability; versioning enabled", "~$5 (yr 1) → $24 (yr 7)"],
        ["Cold Archive (audit, 5–7 yr)", "S3 Glacier Instant Retrieval", "Year 5+: growing ~5 GB/yr", "FCA 7-year retention; 24-hr retrieval", "<$1/mo until year 5"],
    ],
    col_widths=[1.8, 1.6, 2.0, 1.8, 1.3],
    hdr_color="2C5F8A"
)

make_table(
    ["Storage Component", "Size", "Growth Rate", "7-Year Total", "AWS Service"],
    [
        ["PostgreSQL hot tier (2 yr)",     "Year 1: ~25 GB",    "+25 GB/yr", "~50 GB at yr 2 → archive",     "RDS gp3 (auto-expand)"],
        ["Object storage (warm tier)",     "Year 1: ~50 GB",    "+20 GB/yr", "~190 GB at yr 7",               "S3 Standard"],
        ["Cold archive (glacier, yr 5–7)", "Year 5: ~25 GB",    "+5 GB/yr",  "~35 GB in Glacier",             "S3 Glacier"],
        ["Kafka log retention",            "~30 GB (22 topics)","Stable",    "Config-controlled; capped",      "MSK EBS (per broker ×3)"],
        ["Observability (Prometheus TSDB)","~50 GB",            "+5 GB/yr",  "~85 GB",                         "EBS gp3"],
        ["TOTAL estimated 7-year",         "~155 GB yr 1",      "—",         "~360 GB equivalent",             "—"],
    ],
    col_widths=[2.2, 1.2, 1.1, 1.5, 1.8],
    hdr_color="2C5F8A"
)

spacer(4)
note_box(
    "P1 Blue-Green buffer: during deployment of Silver PS25/12 services, the cluster needs capacity "
    "for both Blue (current) and Green (new) pod sets simultaneously. The 3-node silver group "
    "(6 vCPU, 24 GB usable) has ~40% headroom above the 2-replica baseline, sufficient for "
    "Green pod startup before Blue is retired.",
    label="BLUE-GREEN NOTE", color="FFF8E1"
)

divider()

# ════════════════════════════════════
sub_heading("Profile P2 — Medium EMI (Gold Tier)")
# ════════════════════════════════════

body("250K daily transactions · 7.5M/month · Peak TPS: 50 · Batch: ~250 MB · Users: 75 · 99.95% SLA")

make_table(
    ["Node Group", "Node Count", "Instance Type", "vCPU/Node", "RAM/Node", "Total vCPU", "Total RAM", "AZs", "Purpose"],
    [
        ["infra",    "3", "m5.xlarge",  "4",  "16 GB", "12",  "48 GB",  "3 (1/AZ)", "Kong(2), Keycloak(2), Vault(3), Prometheus(2), Grafana(1), OTel, Fluent Bit"],
        ["silver",   "3", "m5.xlarge",  "4",  "16 GB", "12",  "48 GB",  "3 (1/AZ)", "safeguarding(2), reconciliation(2–4), audit(2), governance(2), camel(2), notification(2)"],
        ["gold",     "3", "m5.xlarge",  "4",  "16 GB", "12",  "48 GB",  "3 (1/AZ)", "onboarding-svc(2), wallet-detective(2–4), merchant-risk(2)"],
        ["TOTAL",    "9", "—",          "—",  "—",     "36",  "144 GB", "—",         "Usable after 20% K8s overhead: ~29 vCPU, ~115 GB"],
    ],
    col_widths=[1.0, 0.8, 1.0, 0.8, 0.8, 0.9, 0.9, 1.0, 2.2],
    hdr_color=C_HDR_BG
)

make_table(
    ["Service", "Tech", "Baseline Replicas", "HPA Max", "CPU/Pod", "RAM/Pod", "Notes"],
    [
        ["safeguarding-svc + ARIMA sidecar", "Java + Python sidecar", "2", "10", "1 vCPU",    "3 GB", "Same as P1; sidecar included"],
        ["reconciliation-svc", "Java 17", "2", "8",  "2 vCPU", "4 GB",   "250 MB file; ~250K txns; ~45 min processing; HPA to 4 likely"],
        ["audit-svc",          "Java 17", "2", "6",  "0.5 vCPU","1.5 GB","Higher INSERT volume at 250K/day"],
        ["governance-svc",     "Java 17", "2", "4",  "0.5 vCPU","1.5 GB","Board pack generation larger; FX rate fetch same"],
        ["camel-adapters",     "Camel/Java","2","6", "1 vCPU",  "2 GB",   "250 MB streaming parse; hash check; schema validation"],
        ["notification-svc",   "Node.js", "2", "6",  "0.25 vCPU","0.5 GB","Same pattern; more alert events"],
        ["onboarding-svc",     "Java 17", "2", "6",  "1 vCPU",  "2 GB",   "Gold tier: KYC/AML fan-out; 4-eyes approval workflow; Resilience4j"],
        ["wallet-detective",   "Python 3.11","2","8","2 vCPU",  "4 GB",   "Louvain graph clustering CPU-intensive; nightly batch 02:00"],
        ["merchant-risk",      "Python 3.11","2","6","1 vCPU",  "2 GB",   "Random Forest DNA scorer; daily batch off-peak"],
        ["Kong Gateway",       "Kong 3.6","2","4","0.5 vCPU","1 GB",      "Rate limit increased; more endpoint routes"],
        ["Keycloak 24",        "Java",    "2", "2",  "1 vCPU",  "2 GB",   "More concurrent sessions at 75 users"],
        ["Vault 1.15",         "Go",      "3", "3",  "0.25 vCPU","0.5 GB","Same as P1"],
        ["Observability stack","Multi",   "4", "—",  "1.5 vCPU","4 GB",   "More metrics from Gold pods; Grafana dashboards expand"],
    ],
    col_widths=[1.9, 1.5, 1.0, 0.7, 0.9, 0.9, 2.4],
    hdr_color="2C5F8A"
)

make_table(
    ["Managed Service", "AWS SKU", "Spec", "HA Config", "Monthly Cost"],
    [
        ["PostgreSQL 16 Primary", "RDS db.m5.xlarge Multi-AZ", "4 vCPU, 16 GB, 500 GB gp3", "Multi-AZ; 15-min backup", "$333 + $40 storage = $373"],
        ["PostgreSQL Read Replicas ×2", "RDS db.m5.large ×2", "2 vCPU, 8 GB each", "Read replicas for dashboard / reports", "2 × $83 + 2 × $20 = $206"],
        ["Kafka 3.6 — 3 brokers", "MSK kafka.m5.large ×3", "2 vCPU, 8 GB; 500 GB EBS each", "3-AZ; RF=3; 6 partitions/topic", "3 × $174 + $50 = $572"],
        ["Redis 7 — 3-node cluster", "ElastiCache cache.m5.large ×3", "2 vCPU, 6 GB per node", "3-node cluster; idempotency keys + FX cache + KPI cache", "3 × $139 = $417"],
        ["Object Storage", "Amazon S3", "~250 GB yr 1; grows ~50 GB/yr", "KYC docs, audit packs, reconciliation reports, board packs", "~$12/mo yr 1 → $80/mo yr 7"],
    ],
    col_widths=[1.8, 1.6, 2.0, 1.8, 1.3],
    hdr_color="2C5F8A"
)

make_table(
    ["Storage Component", "Year 1 Size", "Growth Rate", "7-Year Total"],
    [
        ["PostgreSQL hot tier",        "~125 GB",    "+125 GB/yr",  "~250 GB at yr 2 → archive"],
        ["Object storage (S3)",        "~250 GB",    "+50 GB/yr",   "~600 GB at yr 7"],
        ["Cold archive (Glacier)",     "Year 5+",    "+15 GB/yr",   "~45 GB in Glacier"],
        ["Kafka + observability EBS",  "~200 GB",    "Stable",      "~200 GB (log rotation)"],
        ["TOTAL 7-year estimated",     "~575 GB",    "—",           "~1,095 GB equivalent"],
    ],
    col_widths=[2.2, 1.4, 1.3, 3.1],
    hdr_color="2C5F8A"
)

note_box(
    "wallet-detective Louvain re-clustering is the primary CPU bottleneck for P2. At 250K daily transactions, "
    "the graph can contain 50K+ wallet nodes. Nightly clustering (02:00) should be scheduled before the "
    "reconciliation window (04:30) to avoid CPU contention on the gold node group.",
    label="AI WORKLOAD NOTE", color="FFF8E1"
)

divider()

# ════════════════════════════════════
sub_heading("Profile P3 — Large EMI (Platinum Tier)")
# ════════════════════════════════════

body("1M daily transactions · 30M/month · Peak TPS: 200 · Batch: ~1 GB · Users: 300 · 99.95% SLA")

make_table(
    ["Node Group", "Node Count", "Instance Type", "vCPU/Node", "RAM/Node", "Total vCPU", "Total RAM", "AZs", "Purpose"],
    [
        ["infra",    "3", "m5.2xlarge",  "8",  "32 GB", "24",  "96 GB",  "3 (1/AZ)", "Kong(2–4), Keycloak(2), Vault(3), Prometheus(2), Grafana(2), OTel, Fluent Bit — higher metrics volume"],
        ["silver",   "3", "m5.2xlarge",  "8",  "32 GB", "24",  "96 GB",  "3 (1/AZ)", "reconciliation peaks to 6–8 replicas; audit scales to 6; safeguarding to 4"],
        ["gold",     "3", "m5.2xlarge",  "8",  "32 GB", "24",  "96 GB",  "3 (1/AZ)", "wallet-detective scales 4–8 (Louvain on 1M+ nodes); merchant-risk scales 4–6"],
        ["platinum", "3", "m5.xlarge",   "4",  "16 GB", "12",  "48 GB",  "3 (1/AZ)", "compliance-copilot(2–4), sales-engine(2–4), churn-predictor(2–4), mlflow-server(2), intelligence-hub(2–4)"],
        ["TOTAL",    "12","—",           "—",  "—",     "84",  "336 GB", "—",         "Usable after 20% K8s overhead: ~67 vCPU, ~269 GB"],
    ],
    col_widths=[1.0, 0.8, 1.1, 0.8, 0.9, 0.9, 0.9, 0.9, 2.4],
    hdr_color=C_HDR_BG
)

make_table(
    ["Service", "Namespace", "Baseline Replicas", "HPA Max", "CPU/Pod", "RAM/Pod", "AI Model"],
    [
        ["safeguarding-svc + sidecar", "silver", "2", "10", "1.5 vCPU", "4 GB", "ARIMA breach predictor"],
        ["reconciliation-svc",  "silver",   "2", "8",  "2 vCPU",  "4 GB",  "—"],
        ["audit-svc",           "silver",   "2", "6",  "1 vCPU",  "2 GB",  "—"],
        ["governance-svc",      "silver",   "2", "4",  "1 vCPU",  "2 GB",  "—"],
        ["camel-adapters",      "silver",   "2", "6",  "1 vCPU",  "2 GB",  "—"],
        ["notification-svc",    "silver",   "2", "6",  "0.5 vCPU","1 GB",  "—"],
        ["onboarding-svc",      "gold",     "2", "6",  "1.5 vCPU","3 GB",  "—"],
        ["wallet-detective",    "gold",     "2", "8",  "2 vCPU",  "4 GB",  "Louvain graph clustering"],
        ["merchant-risk",       "gold",     "2", "6",  "1.5 vCPU","3 GB",  "Random Forest DNA scorer"],
        ["compliance-copilot",  "platinum", "2", "4",  "1 vCPU",  "2 GB",  "Jinja2 SAR template"],
        ["sales-engine",        "platinum", "2", "4",  "1 vCPU",  "2 GB",  "Collaborative Filtering ALS"],
        ["churn-predictor",     "platinum", "2", "4",  "1 vCPU",  "2 GB",  "Logistic Regression ensemble"],
        ["intelligence-hub",    "platinum", "2", "4",  "0.5 vCPU","1 GB",  "InsightFeed read model (CQRS)"],
        ["mlflow-server",       "platinum", "2", "2",  "1 vCPU",  "2 GB",  "Model registry; Staging→Production lifecycle"],
        ["Kong + Keycloak + Vault + Obs.", "infra", "7+3+3+6", "—", "—", "—", "—"],
    ],
    col_widths=[2.0, 1.0, 1.1, 0.8, 0.9, 0.9, 2.0],
    hdr_color="2C5F8A"
)

make_table(
    ["Managed Service", "AWS SKU", "Spec", "Notes", "Monthly Cost"],
    [
        ["PostgreSQL Primary", "RDS db.r5.2xlarge Multi-AZ", "8 vCPU, 64 GB, 2 TB gp3", "r5 for RAM-intensive 30M txns/month; Multi-AZ", "$911 + $160 = $1,071"],
        ["PostgreSQL Read Replicas ×2", "RDS db.m5.2xlarge ×2", "8 vCPU, 32 GB each", "Dashboard + report + audit reads", "2 × $312 + 2 × $80 = $784"],
        ["Kafka 3.6 — 3 brokers", "MSK kafka.m5.xlarge ×3", "4 vCPU, 16 GB; 2 TB EBS each", "Higher throughput for 10K EPS peaks; 6 partitions", "3 × $347 + $200 = $1,241"],
        ["Redis 7 — 3-node cluster", "ElastiCache cache.m5.xlarge ×3", "4 vCPU, 12 GB; cluster mode", "Large KPI cache + idempotency at 1M txns/day", "3 × $277 = $831"],
        ["Object Storage", "Amazon S3 Standard + Glacier", "~500 GB yr 1; grows ~100 GB/yr", "KYC docs, SAR packs, board packs, ML artifacts (MLflow)", "~$50/mo yr 1 → $230/mo yr 7"],
    ],
    col_widths=[1.8, 1.8, 1.9, 1.9, 1.1],
    hdr_color="2C5F8A"
)

make_table(
    ["Storage Component", "Year 1 Size", "Growth Rate", "7-Year Total"],
    [
        ["PostgreSQL hot tier",        "~500 GB",     "+500 GB/yr",   "~1 TB at yr 2 → archive"],
        ["Object storage (S3)",        "~500 GB",     "+100 GB/yr",   "~1.2 TB at yr 7"],
        ["MLflow artefacts (MinIO/S3)","~100 GB",     "+30 GB/yr",    "~310 GB at yr 7"],
        ["Cold archive (Glacier)",     "Year 5+",     "+50 GB/yr",    "~150 GB in Glacier"],
        ["Kafka + observability EBS",  "~800 GB",     "Stable (log rotation)", "~800 GB"],
        ["TOTAL 7-year estimated",     "~1.9 TB yr 1","—",            "~3.5 TB equivalent"],
    ],
    col_widths=[2.2, 1.4, 1.5, 3.0],
    hdr_color="2C5F8A"
)

note_box(
    "P3 Platinum introduces MLflow model registry. Model artefacts (scikit-learn pickles, SHAP baselines) "
    "are stored in S3 (MLflow artifact store). All 7 AI models load artefacts at pod startup — model load "
    "time 2–5 s per pod (per architecture §6.5). HPA scale-out must account for this warm-up period; "
    "readiness probe is not Ready until /health returns 200 post-model-load.",
    label="MLFLOW NOTE", color="F3E5F5"
)

divider()

# ════════════════════════════════════
sub_heading("Profile P4 — Enterprise EMI (Platinum Tier — Maximum Scale)")
# ════════════════════════════════════

body("5M+ daily transactions · 150M/month · Peak TPS: 600–1,000 · Batch: ~5 GB · Users: 500–1,000 · 99.95% SLA")

make_table(
    ["Node Group", "Node Count", "Instance Type", "vCPU/Node", "RAM/Node", "Total vCPU", "Total RAM", "AZs", "Purpose"],
    [
        ["infra",    "6", "m5.2xlarge",  "8",  "32 GB", "48",  "192 GB", "3 (2/AZ)", "INFRA doubled for high observability metric volume; Kong scales to 6–8 replicas"],
        ["silver",   "6", "m5.2xlarge",  "8",  "32 GB", "48",  "192 GB", "3 (2/AZ)", "reconciliation at 8 replicas; audit at 6; camel at 6; Blue-Green buffer included"],
        ["gold",     "6", "m5.4xlarge",  "16", "64 GB", "96",  "384 GB", "3 (2/AZ)", "wallet-detective at 8 replicas (Louvain on 5M+ wallet events CPU intensive); merchant-risk 6"],
        ["platinum", "3", "m5.2xlarge",  "8",  "32 GB", "24",  "96 GB",  "3 (1/AZ)", "compliance-copilot(4), churn-predictor(4), sales-engine(4), intelligence-hub(4), mlflow(2)"],
        ["TOTAL",    "21","—",           "—",  "—",     "216", "864 GB", "—",         "Usable after 20% K8s overhead: ~173 vCPU, ~691 GB"],
    ],
    col_widths=[1.0, 0.8, 1.1, 0.8, 0.9, 0.9, 0.9, 0.9, 2.4],
    hdr_color=C_HDR_BG
)

make_table(
    ["Managed Service", "AWS SKU", "Spec", "Notes", "Monthly Cost"],
    [
        ["PostgreSQL Primary",     "RDS db.r5.4xlarge Multi-AZ", "16 vCPU, 128 GB, 10 TB gp3", "r5.4xlarge for 150M txn/month write load", "~$2,500 + $800 = $3,300"],
        ["PostgreSQL Read Replicas ×3", "RDS db.r5.2xlarge ×3", "8 vCPU, 64 GB each; 2 TB", "3 read replicas: dashboard, audit reads, report generation", "3 × $455 + 3 × $160 = $1,845"],
        ["Kafka 3.6 — 3 brokers",  "MSK kafka.m5.2xlarge ×3", "8 vCPU, 32 GB; 10 TB EBS/broker", "10K+ EPS sustained; partition expansion to 12/topic may be needed", "3 × $695 + $1,000 = $3,085"],
        ["Redis 7",                "ElastiCache r6g.xlarge ×6", "4 vCPU, 26 GB; cluster sharded", "Sharded Redis for high idempotency throughput; FX + KPI at scale", "6 × $266 = $1,596"],
        ["Object Storage",         "S3 Standard + Glacier",    "~2.5 TB yr 1; grows ~500 GB/yr", "ML artefacts + KYC + SAR + audit evidence packs", "~$200/mo yr 1 → $600/mo yr 7"],
    ],
    col_widths=[1.8, 1.8, 1.9, 1.9, 1.1],
    hdr_color="2C5F8A"
)

make_table(
    ["Storage Component", "Year 1 Size", "Growth Rate", "7-Year Total"],
    [
        ["PostgreSQL hot tier",         "~2.5 TB",     "+2.5 TB/yr", "~5 TB at yr 2 → archive"],
        ["Object storage (S3)",         "~2.5 TB",     "+500 GB/yr", "~6 TB at yr 7"],
        ["MLflow artefacts + per-client","~200 GB",    "+50 GB/yr",  "~550 GB at yr 7"],
        ["Cold archive (Glacier)",       "Year 5+",    "+200 GB/yr", "~600 GB in Glacier"],
        ["Kafka + observability EBS",    "~3 TB",       "Stable",     "~3 TB (partition expansion managed)"],
        ["TOTAL 7-year estimated",       "~8.2 TB yr 1","—",         "~15 TB equivalent"],
    ],
    col_widths=[2.2, 1.4, 1.5, 3.0],
    hdr_color="2C5F8A"
)

note_box(
    "Enterprise: Kafka partition expansion is likely required. Architecture §13.3 specifies: when consumer lag "
    "exceeds 10,000 messages for 5 minutes, add 6 partitions per affected topic. At 5M transactions/day, "
    "reconciliation.batch.received may require 12 partitions during peak. MSK supports partition expansion "
    "without downtime; consumer groups rebalance automatically.",
    label="KAFKA SCALING NOTE", color="FFF8E1"
)

note_box(
    "Enterprise: 3 PostgreSQL read replicas recommended (vs 2 for smaller profiles) due to concurrent "
    "dashboard access (500+ users), FCA return generation, audit log queries, and report downloads all "
    "competing on read traffic. PgBouncer max 500 connections applies per instance.",
    label="DATABASE NOTE", color="E8F5E9"
)

# ────────────────────────────────────────────────────────────────────────────
section_heading("SECTION 4 — Tier-Based Deployment Mapping")
# ────────────────────────────────────────────────────────────────────────────

body("The platform's commercial tiers (Silver / Gold / Platinum) map directly to Kubernetes namespace deployment and infrastructure delta. Each tier is a strict superset of the tier below. Tier upgrades are executed via Helm upgrade — zero downtime.")

make_table(
    ["Infrastructure Component", "Silver", "Gold (delta)", "Platinum (delta)", "Notes"],
    [
        ["K8s namespaces active",  "infra + silver",       "+ gold namespace",       "+ platinum namespace",          "Namespace added via Helm values; no data migration"],
        ["Service pods",           "6 services",           "+3 services",            "+5 services + mlflow",          "See §3 for full pod list per tier"],
        ["PostgreSQL schemas",     "5 schemas",            "+3 schemas",             "+2 schemas",                    "safeguarding, reconciliation, audit, governance, notification // + onboarding, wallet_detective, merchant_risk // + compliance_copilot, intelligence"],
        ["Kafka topics active",    "6 topics + 6 DLQs",    "+2 topics + 2 DLQs",    "+2 topics + 2 DLQs",            "onboarding.kyc.result + wallet.cluster.updated | compliance.case.escalated + intelligence.insight.generated"],
        ["RDS storage growth",     "+50 GB/yr (hot tier)", "+125 GB/yr additional",  "+500 GB/yr additional",         "Grows with onboarding (KYC/AML) + wallet cluster history"],
        ["S3 object storage",      "+20 GB/yr",            "+50 GB/yr additional",   "+100 GB/yr + MLflow artefacts", "KYC docs stored at Gold; SAR packs + ML artefacts at Platinum"],
        ["Redis memory demand",    "FX cache + idem keys", "+wallet cluster cache",  "+insight feed cache + model keys","Platinum has larger Redis requirement for InsightFeed KPI cache"],
        ["AI models deployed",     "ARIMA (sidecar only)", "+Louvain + Random Forest + Isolation Forest", "+Jinja2 SAR + Logistic Regression + ALS + MLflow lifecycle", "All CPU-based; no GPU"],
        ["MLflow server",          "Not deployed",         "Not deployed",           "2 replicas in platinum ns",     "Model staging/promotion; S3 artefact store; Keycloak-protected"],
        ["WebSocket (intelligence-hub)", "Not deployed",   "Not deployed",           "Deployed; HPA on WS conns",     "Max 500 concurrent WS connections per pod; JWT-validated"],
        ["Kong rate limit config", "1,000 req/min",        "1,000 req/min (standard)","5,000 req/min configurable",   "Enterprise clients may need 5,000/min (§16.1)"],
        ["RBAC roles active",      "5 roles (no ML_ENG, ACCOUNT_MGR)", "+ONBOARDING_OFFICER", "+ML_ENGINEER + ACCOUNT_MANAGER", "ML_ENGINEER: MLflow promotion; ACCOUNT_MANAGER: churn/upsell read-only"],
        ["Keycloak realm policies","MFA for ADMIN + COMPLIANCE_OFFICER", "+ONBOARDING_OFFICER", "+ML_ENGINEER",       "ACCOUNT_MANAGER does not require MFA (read-only, no regulatory actions)"],
        ["Infrastructure cost delta","Baseline",           "+£300–700/mo estimate", "+£1,200–3,000/mo estimate",     "Driven by additional K8s nodes + S3 artefacts + Platinum AI pods"],
    ],
    col_widths=[2.0, 1.4, 1.9, 1.9, 1.8],
    hdr_color=C_SECTION
)

spacer(4)
note_box(
    "Live tier upgrade procedure (§15.6): TSG raises change request → billing activates licence key → "
    "ArgoCD detects Helm values.yaml change → helm upgrade adds new namespace + pods (existing pods unaffected) "
    "→ Flyway migrations run for new schemas → readiness probes confirm new pods healthy → Kong adds new route rules "
    "→ Keycloak activates new RBAC permissions. Elapsed time: ~7 minutes. Zero downtime.",
    label="TIER UPGRADE SLA", color="E8F5E9"
)

# ────────────────────────────────────────────────────────────────────────────
section_heading("SECTION 5 — Cost Estimation Summary")
# ────────────────────────────────────────────────────────────────────────────

body("All costs in USD/month, AWS eu-west-2 (London), on-demand pricing. Three cost bands are provided:")
bullet("HIGH: On-demand EC2 / RDS / MSK / ElastiCache — no commitment")
bullet("MID: 1-year Reserved Instances / Savings Plans (30–40% compute saving)")
bullet("LOW: 1-year Reserved + right-sizing + Spot for non-critical pods (40–50% total saving)")

spacer(4)
note_box(
    "Spot Instances are viable for non-critical, stateless pods: notification-svc, sales-engine, "
    "churn-predictor, intelligence-hub (read-only CQRS). NOT recommended for safeguarding-svc, "
    "reconciliation-svc, audit-svc (FCA SLA-critical) or stateful pods (Kafka, PostgreSQL).",
    label="SPOT INSTANCE GUIDANCE", color="FFF8E1"
)

sub_heading("5.1 Monthly Cost Summary Table")
make_table(
    ["Profile", "Tier", "EC2 Compute\n(EKS nodes)", "Managed Services\n(RDS+MSK+Cache)", "Storage\n(EBS+S3)", "Network\n(ALB+NAT+Transfer)", "EKS Control\nPlane", "Total HIGH\n(On-Demand)", "Total MID\n(1yr Reserved)", "Total LOW\n(Reserved+Spot)"],
    [
        ["P1 — Small",      "Silver",   "$468",   "$1,273",  "$45",   "$75",  "$73", "~$1,934",  "~$1,400",  "~$1,150"],
        ["P2 — Medium",     "Gold",     "$1,404", "$1,568",  "$120",  "$130", "$73", "~$3,295",  "~$2,450",  "~$2,000"],
        ["P3 — Large",      "Platinum", "$3,744", "$3,927",  "$350",  "$350", "$73", "~$8,444",  "~$6,200",  "~$5,000"],
        ["P4 — Enterprise", "Platinum", "$9,438", "$9,826",  "$1,200","$950", "$73", "~$21,487", "~$15,800", "~$12,500"],
    ],
    col_widths=[1.0, 0.8, 1.1, 1.4, 0.8, 1.0, 0.7, 1.1, 1.1, 1.1],
    hdr_color=C_SECTION
)

sub_heading("5.2 Detailed Cost Breakdown — P1 Small EMI (Silver)")
make_table(
    ["Cost Component", "SKU / Detail", "Unit Cost", "Units", "Monthly (HIGH)"],
    [
        ["EC2 — infra node group",        "3× m5.xlarge",                    "$156/mo/node",  "3",    "$468"],
        ["EC2 — silver node group",       "3× m5.large",                     "$78/mo/node",   "3",    "$234"],
        ["EKS Control Plane",             "Managed",                          "$73/mo",        "1",    "$73"],
        ["RDS PostgreSQL Multi-AZ",       "db.m5.large primary + 200 GB gp3", "$166+$16",      "1",    "$182"],
        ["RDS Read Replicas ×2",          "db.t3.medium ×2 + 100 GB each",    "$53+$8 each",   "2",    "$122"],
        ["MSK Kafka — 3 brokers",         "kafka.m5.large × 3 + 300 GB EBS",  "$174 + $10/broker", "3", "$552"],
        ["ElastiCache Redis — 3 nodes",   "cache.m5.large × 3",               "$139/node",     "3",    "$417"],
        ["S3 Standard (object storage)",  "~50 GB yr 1",                       "$0.023/GB",    "50 GB","$5"],
        ["EBS gp3 (observability TSDB)",  "100 GB",                            "$0.08/GB",     "100",  "$8"],
        ["ALB",                           "Application Load Balancer",         "~$25 base",    "1",    "$25"],
        ["NAT Gateway",                   "1 per AZ ×3 + data transfer",      "~$11/AZ",      "3",    "$33"],
        ["Data transfer outbound",        "~50 GB/mo (API responses)",         "$0.09/GB",     "50 GB","$5"],
        ["Cloudflare (WAF + DDoS)",       "Cloudflare Pro/Business (SaaS)",    "~$25–$200/mo", "1",    "$25"],
        ["TOTAL — On-Demand (HIGH)",      "—",                                 "—",            "—",    "~$2,149"],
        ["TOTAL — 1yr Reserved (MID)",    "30% EC2+RDS+MSK saving",            "—",            "—",    "~$1,600"],
        ["TOTAL — Reserved+Spot (LOW)",   "45% saving overall",                "—",            "—",    "~$1,300"],
    ],
    col_widths=[2.2, 2.1, 1.3, 0.8, 1.1],
    hdr_color="2C5F8A"
)

sub_heading("5.3 Detailed Cost Breakdown — P2 Medium EMI (Gold)")
make_table(
    ["Cost Component", "SKU / Detail", "Unit Cost", "Units", "Monthly (HIGH)"],
    [
        ["EC2 — infra node group",        "3× m5.xlarge",                    "$156/mo",      "3",    "$468"],
        ["EC2 — silver node group",       "3× m5.xlarge",                    "$156/mo",      "3",    "$468"],
        ["EC2 — gold node group",         "3× m5.xlarge",                    "$156/mo",      "3",    "$468"],
        ["EKS Control Plane",             "Managed",                          "$73/mo",       "1",    "$73"],
        ["RDS PostgreSQL Multi-AZ",       "db.m5.xlarge primary + 500 GB",   "$333+$40",     "1",    "$373"],
        ["RDS Read Replicas ×2",          "db.m5.large ×2 + 250 GB each",    "$83+$20 each", "2",    "$206"],
        ["MSK Kafka — 3 brokers",         "kafka.m5.large ×3 + 500 GB EBS",  "$174 + $17/broker","3","$572"],
        ["ElastiCache Redis — 3 nodes",   "cache.m5.large ×3",               "$139/node",    "3",    "$417"],
        ["S3 Standard + Glacier",         "~250 GB yr 1",                     "$0.023/GB",    "250",  "$12"],
        ["EBS (observability)",           "200 GB",                           "$0.08/GB",     "200",  "$16"],
        ["ALB + NAT + Transfer",          "—",                               "—",            "—",    "$105"],
        ["Cloudflare",                    "Business plan",                    "~$200/mo",     "1",    "$200"],
        ["TOTAL — On-Demand (HIGH)",      "—",                                "—",            "—",    "~$3,378"],
        ["TOTAL — 1yr Reserved (MID)",    "30% saving",                       "—",            "—",    "~$2,500"],
        ["TOTAL — Reserved+Spot (LOW)",   "42% saving overall",               "—",            "—",    "~$2,050"],
    ],
    col_widths=[2.2, 2.1, 1.3, 0.8, 1.1],
    hdr_color="2C5F8A"
)

sub_heading("5.4 Detailed Cost Breakdown — P3 Large EMI (Platinum)")
make_table(
    ["Cost Component", "SKU / Detail", "Unit Cost", "Units", "Monthly (HIGH)"],
    [
        ["EC2 — infra node group",        "3× m5.2xlarge",                   "$312/mo",      "3",    "$936"],
        ["EC2 — silver node group",       "3× m5.2xlarge",                   "$312/mo",      "3",    "$936"],
        ["EC2 — gold node group",         "3× m5.2xlarge",                   "$312/mo",      "3",    "$936"],
        ["EC2 — platinum node group",     "3× m5.xlarge",                    "$156/mo",      "3",    "$468"],
        ["EKS Control Plane",             "Managed",                          "$73/mo",       "1",    "$73"],
        ["RDS PostgreSQL r5.2xlarge",     "Multi-AZ + 2 TB gp3",             "$911+$160",    "1",    "$1,071"],
        ["RDS Read Replicas ×2",          "db.m5.2xlarge ×2 + 1 TB each",    "$312+$80 each","2",    "$784"],
        ["MSK Kafka m5.xlarge ×3",        "3 brokers + 2 TB EBS each",       "$347 + $200/broker","3","$1,241"],
        ["ElastiCache Redis m5.xlarge ×3","3-node cluster",                  "$277/node",    "3",    "$831"],
        ["S3 Standard + Glacier",         "~500 GB yr 1 + MLflow artefacts", "$0.023/GB",    "600",  "$55"],
        ["EBS (observability + misc)",    "500 GB",                           "$0.08/GB",     "500",  "$40"],
        ["Network (ALB + NAT + egress)",  "300 concurrent users; API traffic","—",            "—",    "$350"],
        ["Cloudflare Business",           "Enterprise plan",                  "~$500/mo",     "1",    "$500"],
        ["TOTAL — On-Demand (HIGH)",      "—",                                "—",            "—",    "~$8,221"],
        ["TOTAL — 1yr Reserved (MID)",    "28% saving",                       "—",            "—",    "~$5,950"],
        ["TOTAL — Reserved+Spot (LOW)",   "40% saving overall",               "—",            "—",    "~$4,950"],
    ],
    col_widths=[2.2, 2.1, 1.3, 0.8, 1.1],
    hdr_color="2C5F8A"
)

sub_heading("5.5 Detailed Cost Breakdown — P4 Enterprise EMI (Platinum)")
make_table(
    ["Cost Component", "SKU / Detail", "Unit Cost", "Units", "Monthly (HIGH)"],
    [
        ["EC2 — infra node group",        "6× m5.2xlarge",                   "$312/mo",      "6",    "$1,872"],
        ["EC2 — silver node group",       "6× m5.2xlarge",                   "$312/mo",      "6",    "$1,872"],
        ["EC2 — gold node group",         "6× m5.4xlarge",                   "$625/mo",      "6",    "$3,750"],
        ["EC2 — platinum node group",     "3× m5.2xlarge",                   "$312/mo",      "3",    "$936"],
        ["EKS Control Plane",             "Managed",                          "$73/mo",       "1",    "$73"],
        ["RDS PostgreSQL r5.4xlarge",     "Multi-AZ + 10 TB gp3",            "~$2,500+$800", "1",    "$3,300"],
        ["RDS Read Replicas ×3",          "db.r5.2xlarge ×3 + 2 TB each",    "$455+$160 each","3",   "$1,845"],
        ["MSK Kafka m5.2xlarge ×3",       "3 brokers + 10 TB EBS each",      "$695 + $1,000/broker","3","$3,085"],
        ["ElastiCache Redis r6g.xlarge ×6","Sharded cluster, 6 nodes",       "$266/node",    "6",    "$1,596"],
        ["S3 Standard + Glacier",         "~2.5 TB yr 1 + ML artefacts",     "$0.023/GB",    "2,500","$200"],
        ["EBS (observability + misc)",    "1 TB",                             "$0.08/GB",     "1,000","$80"],
        ["Network (ALB + NAT + egress)",  "1,000 users; bulk API traffic",    "—",            "—",    "$950"],
        ["Cloudflare Enterprise",         "Enterprise plan",                  "~$1,000/mo",   "1",    "$1,000"],
        ["TOTAL — On-Demand (HIGH)",      "—",                                "—",            "—",    "~$20,559"],
        ["TOTAL — 1yr Reserved (MID)",    "~25% saving (MSK/RDS large)",      "—",            "—",    "~$15,400"],
        ["TOTAL — Reserved+Spot (LOW)",   "~38% saving overall",              "—",            "—",    "~$12,750"],
    ],
    col_widths=[2.2, 2.1, 1.3, 0.8, 1.1],
    hdr_color="2C5F8A"
)

spacer(4)
sub_heading("5.6 Annual Cost Summary & 7-Year Total Cost of Ownership")
make_table(
    ["Profile", "Monthly (HIGH)", "Annual (HIGH)", "Monthly (MID)", "Annual (MID)", "7-Year TCO (MID)\nincl. storage growth"],
    [
        ["P1 — Small EMI (Silver)",      "~$2,150",  "~$25,800",  "~$1,600",  "~$19,200",  "~$140,000"],
        ["P2 — Medium EMI (Gold)",       "~$3,380",  "~$40,560",  "~$2,500",  "~$30,000",  "~$220,000"],
        ["P3 — Large EMI (Platinum)",    "~$8,220",  "~$98,640",  "~$5,950",  "~$71,400",  "~$530,000"],
        ["P4 — Enterprise EMI (Plat.)",  "~$20,560", "~$246,720", "~$15,400", "~$184,800", "~$1,370,000"],
    ],
    col_widths=[1.8, 1.2, 1.2, 1.2, 1.2, 2.2],
    hdr_color=C_SECTION
)
note_box(
    "7-Year TCO includes annual storage growth (hot → warm → cold archive), increasing Kafka EBS "
    "usage, and S3 object growth. It does NOT include: platform licence fees (TSG/SEQATO contract), "
    "Cloudflare costs, operational/DevOps staff, or disaster recovery environment costs.",
    label="TCO NOTE"
)

# ────────────────────────────────────────────────────────────────────────────
section_heading("SECTION 6 — Observations, Optimisations & Risk Analysis")
# ────────────────────────────────────────────────────────────────────────────

sub_heading("6.1 Cost Optimisation Opportunities")
make_table(
    ["Optimisation", "Applicable Profiles", "Estimated Saving", "Implementation Notes"],
    [
        ["1-year Reserved Instances for EC2 + RDS", "All profiles", "25–35% on compute + DB", "Commit after 3-month on-demand observation to right-size first"],
        ["Compute Savings Plans for EKS worker nodes", "All profiles", "20–30% on EC2", "More flexible than RIs — apply across instance families"],
        ["Spot Instances for non-critical pods", "P2, P3, P4", "50–70% on eligible pods", "notification-svc, sales-engine, churn-predictor, intelligence-hub — all stateless + HPA-managed"],
        ["MSK 1-year reserved brokers", "All profiles", "20–25% on Kafka", "Kafka brokers run 24×7; commit after 1 month"],
        ["ElastiCache Reserved Nodes (1yr)", "All profiles", "20–30% on Redis", "Redis cluster is always-on; minimal risk in committing"],
        ["S3 Intelligent-Tiering", "P3, P4", "15–30% on object storage", "Auto-moves infrequently accessed objects to cheaper tiers; ideal for MLflow artefacts"],
        ["RDS read replica right-sizing", "P1, P2", "10–20% on replicas", "Replicas for dashboard reads can use db.t3 class for P1/P2; primary must remain m5/r5"],
        ["Graviton3 instances (m7g / r7g)", "All profiles", "10–20% price/performance vs m5", "ARM-based; compatible with Java 17, Python 3.11, Node.js 20, Go. Test compatibility in staging first"],
        ["Shared observability cluster", "Multi-client deployments", "80% per-client saving on observability", "Per §13.4: centralised Prometheus federation aggregates all clients. Grafana can be shared in management plane"],
        ["Cold archive lifecycle policy", "All profiles", "70–85% vs S3 Standard", "Automate S3 → S3-IA (2 yr) → Glacier (5 yr) via S3 Lifecycle Policy. Already specified in architecture §13.5"],
    ],
    col_widths=[2.2, 1.4, 1.1, 3.1],
    hdr_color=C_SECTION
)

sub_heading("6.2 Scaling Risks & Bottlenecks")
make_table(
    ["Risk", "Severity", "Affected Component", "Trigger Condition", "Architecture Mitigation"],
    [
        ["wallet-detective CPU saturation",   "HIGH",   "gold namespace / Python",      "1M+ unique wallet nodes; Louvain re-clustering > 2hr",           "HPA max 8 replicas; schedule nightly at 02:00 before reconciliation. For P4 may require Louvain partitioning (algorithm-level change)"],
        ["reconciliation-svc OOMKilled",      "HIGH",   "silver namespace / Java",      "File > 500 MB; 500K+ transactions in single batch",              "Camel streaming (chunks not full file in memory); HikariCP pool-size 10; heap 4 GB pod limit. P4 may need m5.2xlarge silver nodes"],
        ["Kafka consumer lag accumulation",   "MEDIUM", "Kafka / MSK",                  ">10K messages lag for >5 min",                                   "Prometheus alert → HPA scales consumers → partitions added in multiples of broker count (§13.3)"],
        ["PostgreSQL primary CPU spike",      "MEDIUM", "RDS primary",                  "Nightly write-heavy batch + FX rate refresh concurrent",         "All reads → read replicas via PgBouncer; primary for writes only. Prometheus alert at >80% for 10 min → RDS vertical scale"],
        ["Redis cache eviction during batch", "MEDIUM", "ElastiCache",                  "Large idempotency key set + FX rate cache + KPI cache at 1M+",   "Redis cluster-mode with sufficient memory. If eviction rate >0: increase cache.m5 → cache.r6g (more RAM per $)"],
        ["Blue-Green double-capacity spike",  "LOW",    "All K8s namespaces",           "During PS25/12 service deployment, Blue+Green both running",     "60-second monitoring window; Blue retired after P1 alert check. Node groups sized with 40% headroom. Scheduler pre-scales if alerted"],
        ["MLflow pod cold start (model load)", "LOW",   "platinum namespace",           "HPA adds pod; model loads from S3; readiness probe not Ready for 2–5 s", "Readiness probe enforced. Pre-warming: HPA scale-up triggered at 60% (pre-scale alert) before reaching 70% threshold"],
        ["PgBouncer connection exhaustion",   "LOW",    "PostgreSQL / PgBouncer",       ">50 pods × 10 pool connections = 500 concurrent (max)",         "PgBouncer max 500; at P4 with 50+ pods approaching limit. Solution: PgBouncer pool-size=5 for read replicas; pool-size=10 for primary writes"],
        ["Audit DLQ arrival (P1 SLA breach)", "CRITICAL","audit.event.dlq topic",       "audit-svc unavailable; audit event publish fails after 3 retries","P1 PagerDuty immediately; Outbox pattern ensures no audit data loss (§5.4); audit-svc restarts within 60 s"],
        ["SFTP file > 2 GB (edge case)",      "LOW",    "camel-adapters",               "Client sends batch > Camel 2 GB streaming limit",               "Architecture §18.1: files > 2 GB rejected with RECONCILIATION_OFFICER notification; client must split file"],
    ],
    col_widths=[1.9, 0.7, 1.4, 1.9, 2.7],
    hdr_color=C_SECTION
)

sub_heading("6.3 Key Architectural Constraints Affecting Cost")
make_table(
    ["Constraint", "Cost Impact", "Cannot Be Relaxed?", "Source"],
    [
        ["No multi-tenancy: 1 cluster per EMI client", "Highest cost driver — full stack per client", "YES — FCA data isolation, zero tenant_id columns", "ADR-2, §10.7"],
        ["PostgreSQL primary + 2 read replicas minimum", "3× RDS instances always required", "YES — architecture NFR; read replicas required for reconciliation SLA", "§13.2; NFR §12"],
        ["Kafka 3-broker cluster minimum", "3× MSK brokers always required", "YES — RF=3, min ISR=2, 1 per AZ", "§3.1, §5.2"],
        ["Redis 3-node cluster (HA)", "3× ElastiCache nodes always required", "YES — HA requirement; idempotency key store", "§3.1"],
        ["Blue-Green deployment buffer", "+50% capacity during deployment windows", "YES for PS25/12 services; 60-second rollback SLA", "§10.2"],
        ["7-year audit log retention", "S3 + Glacier costs accumulate over time", "YES — FCA PS25/12 minimum retention", "§7.4 DB Rule 6; §12 NFR"],
        ["INSERT-ONLY audit tables", "Higher storage growth (no DELETE/UPDATE)", "YES — FCA tamper-evidence; SHA-256 hash chain", "§14 ADR-7"],
        ["CPU-only AI inference (no GPU)", "Cost benefit: no GPU nodes required", "YES (by design) — all models CPU-compatible", "§6.3, §6.5"],
        ["HPA minimum 2 replicas per service", "Double the minimum pod count vs single-replica", "YES — HA requirement; SLA 99.95%", "§13.1"],
        ["Vault 3-node Raft cluster", "3× Vault pods always running", "YES — Vault HA; dynamic DB credentials require quorum", "§3.1, §9.4"],
    ],
    col_widths=[2.2, 1.6, 1.3, 1.1],
    hdr_color=C_SECTION
)

sub_heading("6.4 Network Bandwidth Estimation")
make_table(
    ["Profile", "Internal K8s Traffic", "Inbound (SFTP + API)", "Outbound (API resp + FCA + KYC)", "Kafka Inter-Broker Replication", "Total Est. / Month"],
    [
        ["P1 — Small",      "~5 GB/mo",   "~3 GB/mo",   "~5 GB/mo",   "~50 GB/mo",   "~65 GB/mo"],
        ["P2 — Medium",     "~25 GB/mo",  "~15 GB/mo",  "~25 GB/mo",  "~250 GB/mo",  "~315 GB/mo"],
        ["P3 — Large",      "~100 GB/mo", "~60 GB/mo",  "~100 GB/mo", "~1 TB/mo",    "~1.26 TB/mo"],
        ["P4 — Enterprise", "~500 GB/mo", "~300 GB/mo", "~500 GB/mo", "~5 TB/mo",    "~6.3 TB/mo"],
    ],
    col_widths=[1.2, 1.4, 1.4, 1.7, 1.8, 1.5],
    hdr_color=C_SECTION
)
note_box(
    "AWS inter-AZ data transfer is charged at $0.01/GB. Kafka replication is the largest bandwidth "
    "component due to RF=3 across 3 AZs. For P4 with ~5 TB/mo Kafka inter-broker: ~$50/mo "
    "inter-AZ transfer cost. Outbound to internet (FCA portal, KYC APIs, NCA portal) is $0.09/GB.",
    label="NETWORK COST NOTE"
)

sub_heading("6.5 Summary Recommendations by Profile")
make_table(
    ["Profile", "Primary Recommendation", "Cost Priority", "Architecture Watch Points"],
    [
        ["P1 — Small Silver",
         "Start on-demand for 3 months, then commit to 1-year RIs. Use db.t3 for read replicas.",
         "Kafka (MSK) is the largest single cost at ~$550/mo — unavoidable due to RF=3 requirement.",
         "Monitor reconciliation-svc CPU at 50K/day; HPA may never trigger, validating right-sizing."],
        ["P2 — Medium Gold",
         "1-year RIs for infra + silver + gold nodes. Spot for notification-svc (non-critical). "
         "Consider Graviton3 (m7g) after compatibility testing.",
         "wallet-detective Louvain clustering is P2's biggest CPU spike. Schedule at 02:00 to avoid overlap.",
         "KYC/AML provider outbound costs not included — vary by provider contract (Onfido, Jumio etc.)."],
        ["P3 — Large Platinum",
         "1-year RIs for all node groups + RDS + MSK. Spot for sales-engine, churn-predictor, intelligence-hub. "
         "S3 Intelligent-Tiering for MLflow artefacts.",
         "RDS r5.2xlarge Multi-AZ ($911/mo) is highest single line item. Consider Aurora PostgreSQL for "
         "better read replica scaling at this tier.",
         "Monitor wallet-detective HPA — at 1M/day it will regularly reach 6–8 replicas. Pre-scale alert at 60%."],
        ["P4 — Enterprise Platinum",
         "3-year RIs for gold m5.4xlarge nodes (saves 40–45%). MSK reserved brokers. "
         "Consider Aurora Global Database for RDS. Sharded Redis with r6g for best RAM/$ ratio.",
         "Gold node group (wallet-detective + merchant-risk) is the dominant compute cost at ~$3,750/mo. "
         "wallet-detective at scale may benefit from graph partitioning at algorithm level.",
         "Kafka partition expansion from 6→12 will likely be needed at 5M/day. Plan Kafka storage accordingly. "
         "3rd RDS read replica strongly recommended to avoid PgBouncer exhaustion."],
    ],
    col_widths=[1.2, 2.6, 2.0, 2.3],
    hdr_color=C_SECTION
)

spacer(4)
divider()

# ── Closing note ─────────────────────────────────────────────────────────────
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
r = p.add_run("Prepared by SEQATO Software Solutions  ·  TSG 360 EMI Platform  ·  April 2026  ·  CONFIDENTIAL")
r.font.size    = Pt(8)
r.font.italic  = True
r.font.color.rgb = RGBColor.from_string("999999")

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run("Pricing based on AWS eu-west-2 on-demand rates Q1 2026. Actual costs may vary. "
                 "Contact SEQATO DevOps for a client-specific cost model.")
r2.font.size    = Pt(8)
r2.font.italic  = True
r2.font.color.rgb = RGBColor.from_string("999999")

# ════════════════════════════════════════════════════════════════════════════
# SECTION 7 — On-Premise Infrastructure Sizing & Cost
# ════════════════════════════════════════════════════════════════════════════

section_heading("SECTION 7 — On-Premise Infrastructure Sizing & Cost")

body(
    "This section models the hardware required to deploy the TSG 360 EMI platform in a client-owned or "
    "colocation datacenter. On-premise deployment is fully supported by the architecture — every component "
    "runs in Kubernetes with no cloud-native dependencies. Self-managed equivalents replace all managed AWS services."
)

sub_heading("7.1 On-Premise Assumptions")
make_table(
    ["Assumption", "Detail"],
    [
        ["Deployment model",         "Bare-metal Kubernetes (kubeadm) or VMware vSphere on physical servers"],
        ["Self-managed replacements","Kafka StatefulSet (KRaft) replaces MSK; Patroni + PostgreSQL 16 replaces RDS; Redis Sentinel/Cluster replaces ElastiCache; MinIO replaces S3"],
        ["High Availability",        "3 physical servers per tier minimum (1 per fault domain / AZ equivalent). Patroni manages PostgreSQL failover; Kafka KRaft handles broker leader election"],
        ["Load Balancing",           "P1/P2: HAProxy + Keepalived (software, on K8s); P3/P4: F5 BIG-IP hardware HA pair"],
        ["Storage",                  "NVMe SSD (hot tier: OS + databases + Kafka); SAS HDD or additional NVMe for MinIO object storage"],
        ["Networking",               "Redundant 10GbE (P1/P2) or 25GbE/100GbE (P3/P4) ToR switches. Bond/LACP for node NICs"],
        ["Operating System",         "Ubuntu 22.04 LTS (free); all platform components open source (Apache 2.0, MIT, BSD)"],
        ["Software licences",        "All components are open source — $0 software licence cost. Kong CE, Keycloak 24, Vault BSL (internal use), Prometheus/Grafana all free"],
        ["Colocation",               "UK colocation datacenter (London), PUE 1.3, power at £0.12/kWh commercial (~$0.15/kWh). Rack rent is region-specific"],
        ["Maintenance contract",     "Dell ProSupport NBD: 3-year included in server price; post-warranty at ~12% of HW cost per year. Own-DC scenario: in-house ops team allocation instead"],
        ["Hardware refresh cycle",   "5 years (standard server lifecycle). Refresh budget = 50% of original CapEx at year 5"],
        ["Power (UK commercial)",    "£0.12/kWh ≈ $0.15/kWh. PUE 1.3 applied to compute power to include cooling overhead"],
    ],
    col_widths=[2.2, 5.0],
    hdr_color=C_SECTION
)

sub_heading("7.2 Hardware Reference Pricing (Dell PowerEdge, April 2026)")
make_table(
    ["Model", "Processor (×2 socket)", "Cores\n(HT threads)", "RAM", "NVMe Storage", "Approx.\nPrice"],
    [
        ["Dell PowerEdge R650xs", "2× Intel Xeon Silver 4310 (12-core, 2.1GHz)",    "24C / 48T", "192 GB DDR4 ECC", "4× 960 GB NVMe (3.84 TB raw)", "~$11,000"],
        ["Dell PowerEdge R750",   "2× Intel Xeon Gold 6326 (16-core, 2.9GHz)",      "32C / 64T", "256 GB DDR4 ECC", "4× 1.6 TB NVMe (6.4 TB raw)",  "~$19,000"],
        ["Dell PowerEdge R750\n(storage-opt)", "2× Intel Xeon Gold 6326 (16-core)", "32C / 64T", "256 GB DDR4 ECC", "8× 1.6 TB NVMe (12.8 TB raw) + 4× 8 TB SAS", "~$23,000"],
        ["Dell PowerEdge R760",   "2× Intel Xeon Gold 6354 (18-core, 3.0GHz)",      "36C / 72T", "512 GB DDR4 ECC", "8× 1.6 TB NVMe (12.8 TB raw)", "~$28,000"],
        ["Dell PowerEdge R760\n(high-mem)",  "2× Intel Xeon Gold 6354 (18-core)",  "36C / 72T", "1 TB DDR4 ECC",   "12× 3.84 TB NVMe (46 TB raw)", "~$48,000"],
        ["Dell PowerEdge R860",   "4× Intel Xeon Platinum 8360Y (36-core, 2.4GHz)","144C / 288T","1 TB DDR4 ECC",  "8× 3.84 TB NVMe (30.7 TB raw)","~$62,000"],
        ["Dell PowerEdge R860\n(data-tier)", "4× Intel Xeon Platinum 8360Y (36-core)","144C / 288T","2 TB DDR4 ECC","8× 6.4 TB NVMe (51.2 TB raw)", "~$75,000"],
        ["Dell PowerEdge R760\n(MinIO)", "2× Intel Xeon Gold 6354 (18-core)",       "36C / 72T", "256 GB DDR4 ECC", "24× 7.68 TB NVMe (184 TB raw)","~$55,000"],
    ],
    col_widths=[1.8, 2.4, 1.0, 1.2, 2.0, 0.9],
    hdr_color=C_HDR_BG
)

make_table(
    ["Supporting Hardware", "Model / Spec", "Purpose", "Approx. Price"],
    [
        ["10GbE ToR Switch (HA pair)",  "Cisco SG550X-24 (24-port 10GbE managed)",     "P1/P2 redundant switching",          "$1,500 each"],
        ["25GbE ToR Switch",            "Cisco Nexus 93180YC-FX (48× 25GbE + 6× 100GbE uplinks)", "P2/P3 ToR",            "$7,500 each"],
        ["100GbE Spine Switch",         "Cisco Nexus 9336C-FX2 (36× 100GbE QSFP28)", "P4 spine layer",                    "$16,000 each"],
        ["Hardware Load Balancer (HA)", "F5 BIG-IP 2000 series (HA pair)",             "P3/P4 SSL offload + LB",             "$22,000–$40,000"],
        ["UPS (3 kVA)",                 "APC Smart-UPS 3000VA",                        "P1 rack UPS",                        "$2,500"],
        ["UPS (10 kVA)",                "APC SRT10000RMXLT",                           "P2 rack UPS",                        "$5,500"],
        ["UPS (40 kVA)",                "APC Galaxy 5000",                             "P3 two-rack UPS",                    "$20,000"],
        ["UPS (100 kVA)",               "APC Galaxy 5500",                             "P4 multi-rack UPS",                  "$45,000"],
        ["Storage Array (SSD)",         "Dell PowerVault ME5012 (12× 7.68 TB NVMe)",   "P3 supplemental MinIO storage",      "$22,000"],
        ["Storage Array (enterprise)",  "Dell PowerVault ME5024 (24× 7.68 TB NVMe)",   "P4 high-capacity MinIO store",       "$50,000"],
    ],
    col_widths=[2.2, 2.8, 1.9, 1.4],
    hdr_color=C_HDR_BG
)

spacer(4)
note_box(
    "All software components in the on-premise stack are open source: Kubernetes (Apache 2.0), "
    "Kafka 3.6 KRaft (Apache 2.0), PostgreSQL 16 (BSD), Redis 7 (BSD 3-clause / RSALv2 — community edition), "
    "Patroni (MIT), MinIO (AGPL — internal use only, not distributed), Kong Gateway CE (Apache 2.0), "
    "Keycloak 24 (Apache 2.0), HashiCorp Vault 1.15 (BSL 1.1 — internal use OK per ADR-8), "
    "Prometheus + Grafana (Apache 2.0). Software licence cost: $0.",
    label="SOFTWARE LICENCES", color="E8F5E9"
)

sub_heading("7.3 Physical Infrastructure Per Profile")

# ──── P1 On-Premise ────
body("P1 — Small EMI (Silver) · On-Premise Physical Design")
body(
    "All workloads consolidated on 3 identical servers — one per fault domain. "
    "Each server runs: 2 K8s worker roles (infra + silver pods), 1 Kafka broker (StatefulSet), "
    "1 PostgreSQL instance (Patroni: primary on srv-1, replicas on srv-2 and srv-3), "
    "1 Redis node (Sentinel quorum across all 3), 1 MinIO instance (distributed erasure coding).",
    indent=True
)
make_table(
    ["Component", "Qty", "Model", "Spec per Unit", "Role", "Unit CapEx", "Total"],
    [
        ["Application / Data Server", "3",  "Dell R650xs (2U)",     "24 cores, 192 GB RAM, 4×960 GB NVMe + 2×4 TB SAS HDD (MinIO)", "All K8s pods + Kafka + PostgreSQL + Redis + MinIO", "$11,200", "$33,600"],
        ["10GbE ToR Switch (HA pair)", "2", "Cisco SG550X-24",      "24× 10GbE managed, LACP bonding",                               "Redundant switching; bond mode for server NICs",    "$1,500",  "$3,000"],
        ["UPS",                        "1", "APC Smart-UPS 3000VA", "3 kVA / 2.7 kW — covers 3 servers",                            "Power protection; rack shutdown on mains fail",     "$2,500",  "$2,500"],
        ["42U Server Rack",            "1", "APC NetShelter SX",    "42U, 1,200 mm depth, integrated PDU",                           "Physical housing; cable management",                "$1,500",  "$1,500"],
        ["Cables + Misc",              "—", "SFP+, Cat6A, PDU",     "10GbE SFP+ DAC cables, structured cabling",                    "Interconnects",                                      "—",       "$800"],
        ["**TOTAL CAPEX — P1**",       "—", "—",                    "—",                                                             "—",                                                  "—",       "**~$41,400**"],
    ],
    col_widths=[2.0, 0.4, 1.5, 2.2, 1.8, 0.9, 0.9],
    hdr_color="2C5F8A"
)

# ──── P2 On-Premise ────
body("P2 — Medium EMI (Gold) · On-Premise Physical Design")
body(
    "Split into application tier (3 servers) and dedicated data tier (3 servers) for better "
    "I/O isolation between CPU-heavy application pods (wallet-detective Louvain) and "
    "write-intensive data services (Kafka, PostgreSQL). 6 servers total across 2 racks.",
    indent=True
)
make_table(
    ["Component", "Qty", "Model", "Spec per Unit", "Role", "Unit CapEx", "Total"],
    [
        ["App Server (Silver+Gold pods)", "3", "Dell R750 (2U)",          "32 cores, 256 GB RAM, 4×1.6 TB NVMe",                       "safeguarding, reconciliation, audit, governance, camel, notification, onboarding, wallet-detective, merchant-risk + INFRA (Kong, Keycloak, Vault, Observability)", "$19,000", "$57,000"],
        ["Data Server (Kafka+PG+Redis)", "3", "Dell R750 storage-opt (2U)","32 cores, 256 GB RAM, 8×1.6 TB NVMe + 4×8 TB SAS HDD",    "1 Kafka broker + 1 PostgreSQL (Patroni) + 1 Redis (Sentinel) + 1 MinIO node per server",  "$23,000",  "$69,000"],
        ["25GbE ToR Switch (HA pair)",   "2", "Cisco Nexus 93180YC-FX",   "48× 25GbE + 6× 100GbE uplinks",                            "Redundant 25GbE switching; LACP bonds on server NICs",                                   "$7,500",   "$15,000"],
        ["UPS (10 kVA)",                 "2", "APC SRT10000RMXLT",         "10 kVA per UPS; one per rack",                              "Rack-level UPS; graceful shutdown via SNMP",                                             "$5,500",   "$11,000"],
        ["42U Server Racks",             "2", "APC NetShelter SX",         "42U, dual PDU",                                             "Physical housing",                                                                        "$1,500",   "$3,000"],
        ["Cables + Misc",                "—", "SFP28, Cat6A, fiber, PDU",  "25GbE SFP28 DAC; OM4 fiber for inter-rack",                "Interconnects",                                                                           "—",        "$2,000"],
        ["**TOTAL CAPEX — P2**",         "—", "—",                         "—",                                                         "—",                                                                                       "—",        "**~$157,000**"],
    ],
    col_widths=[2.0, 0.4, 1.5, 2.2, 1.8, 0.9, 0.9],
    hdr_color="2C5F8A"
)

# ──── P3 On-Premise ────
body("P3 — Large EMI (Platinum) · On-Premise Physical Design")
body(
    "3-tier physical layout: INFRA servers, Silver+Gold app servers, and high-memory Platinum+Data servers. "
    "9 servers across 3 racks. F5 BIG-IP hardware load balancer pair for SSL offload at scale. "
    "All 7 AI models (CPU-only) run in-process on the Platinum servers.",
    indent=True
)
make_table(
    ["Component", "Qty", "Model", "Spec per Unit", "Role", "Unit CapEx", "Total"],
    [
        ["INFRA servers",                "3", "Dell R760 (2U)",           "36 cores, 512 GB RAM, 8×1.6 TB NVMe",                        "Kong(2), Keycloak(2), Vault(3), Prometheus(2), Grafana(2), OTel, Fluent Bit",           "$28,000", "$84,000"],
        ["Silver+Gold app servers",      "3", "Dell R760 (2U)",           "36 cores, 512 GB RAM, 12×1.6 TB NVMe",                       "safeguarding, reconciliation, audit, governance, camel, notification, onboarding, wallet-detective, merchant-risk", "$33,000", "$99,000"],
        ["Platinum+Data servers",        "3", "Dell R760 high-mem (2U)",  "36 cores, 1 TB RAM, 12×3.84 TB NVMe SSD",                    "compliance-copilot, sales-engine, churn-predictor, mlflow, intelligence-hub + Kafka broker + PostgreSQL (Patroni) + Redis + MinIO", "$48,000", "$144,000"],
        ["25GbE ToR Switches (HA pair)", "4", "Cisco Nexus 93180YC-FX",  "48× 25GbE + 6× 100GbE uplinks; 2 per rack",                 "Redundant 25GbE per rack pair",                                                          "$7,500",  "$30,000"],
        ["F5 BIG-IP 2000 HA pair",       "2", "F5 BIG-IP 2000s",         "8-core, 8 GB, 10 Gbps throughput, SSL offload",              "Hardware LB with SSL offload; active-standby HA; replaces HAProxy",                     "$11,000", "$22,000"],
        ["UPS (40 kVA)",                 "2", "APC Galaxy 5000",          "40 kVA per UPS; one per 2 racks",                            "High-density UPS; extended runtime on N+1 power",                                       "$20,000", "$40,000"],
        ["42U Server Racks",             "3", "APC NetShelter SX",        "42U, dual-bus PDU, KVM over IP",                             "Physical housing",                                                                        "$2,000",  "$6,000"],
        ["Cables + Misc",                "—", "SFP28, OM4 fiber, PDU",   "25GbE SFP28 DAC + OM4 fiber inter-rack cabling",            "Interconnects + cable management",                                                        "—",       "$5,000"],
        ["**TOTAL CAPEX — P3**",         "—", "—",                        "—",                                                          "—",                                                                                       "—",       "**~$430,000**"],
    ],
    col_widths=[2.0, 0.4, 1.5, 2.2, 1.8, 0.9, 0.9],
    hdr_color="2C5F8A"
)

# ──── P4 On-Premise ────
body("P4 — Enterprise EMI (Platinum) · On-Premise Physical Design")
body(
    "4-tier physical layout across 5 racks. 18 servers. Separate MinIO cluster for "
    "high-capacity object storage. 100GbE spine+leaf network. F5 enterprise LB. "
    "Dedicated fault-domain isolation: 3 fault domains of 6 servers each.",
    indent=True
)
make_table(
    ["Component", "Qty", "Model", "Spec per Unit", "Role", "Unit CapEx", "Total"],
    [
        ["INFRA+Control servers",        "3", "Dell R860 (2U)",         "144 cores, 1 TB RAM, 8×3.84 TB NVMe",                       "K8s control plane + Kong(4–8), Keycloak(2), Vault(3), Prometheus, Grafana, OTel; scaled for 5M txn/day metrics volume",        "$62,000", "$186,000"],
        ["Silver+Gold app servers",      "6", "Dell R860 (2U)",         "144 cores, 1 TB RAM, 8×3.84 TB NVMe",                       "All Silver + Gold pods at maximum HPA. wallet-detective 8 replicas, reconciliation 8 replicas, merchant-risk 6 replicas",       "$65,000", "$390,000"],
        ["Platinum+Data servers",        "6", "Dell R860 data-tier (2U)","144 cores, 2 TB RAM, 8×6.4 TB NVMe",                      "Platinum AI pods + Kafka brokers + PostgreSQL Patroni cluster + Redis sharded cluster + outbox relay",                          "$75,000", "$450,000"],
        ["MinIO object storage nodes",   "3", "Dell R760 MinIO (2U)",   "36 cores, 256 GB RAM, 24×7.68 TB NVMe (184 TB/node)",       "Distributed MinIO cluster; erasure coding (4+2); ~370 TB usable. KYC docs, SAR packs, ML artefacts, audit evidence",           "$55,000", "$165,000"],
        ["100GbE Spine Switches",        "2", "Cisco Nexus 9336C-FX2", "36× 100GbE QSFP28 per switch",                              "Spine layer for 100GbE leaf-spine fabric",                                                                                       "$16,000", "$32,000"],
        ["25GbE Leaf Switches (HA pair per rack)","8","Cisco Nexus 93180YC-FX","48× 25GbE + 6× 100GbE uplinks",                    "Leaf layer; 2 per rack; ECMP bonded to spine",                                                                                   "$7,500",  "$60,000"],
        ["F5 BIG-IP 4000 HA pair",       "2", "F5 BIG-IP 4000 series", "16-core, 32 GB, 40 Gbps throughput, SSL + ADC",            "Enterprise hardware LB; active-standby HA; 10,000 req/s capacity",                                                              "$20,000", "$40,000"],
        ["UPS (100 kVA)",                "2", "APC Galaxy 5500",        "100 kVA, N+1 redundant",                                    "Data hall UPS; ~60 min runtime on battery",                                                                                     "$45,000", "$90,000"],
        ["42U Server Racks",             "5", "APC NetShelter SX",      "42U, hot-swap PDU, KVM over IP, cable mgmt",               "Physical housing",                                                                                                               "$2,500",  "$12,500"],
        ["Cables + Misc",                "—", "100GbE QSFP28, SFP28, fiber","OM4 fiber inter-rack; QSFP28 DAC within rack",          "Interconnects + cable management + fiber patch panels",                                                                          "—",       "$15,000"],
        ["**TOTAL CAPEX — P4**",         "—", "—",                       "—",                                                         "—",                                                                                                                              "—",       "**~$1,440,500**"],
    ],
    col_widths=[2.0, 0.4, 1.5, 2.2, 1.8, 0.9, 0.9],
    hdr_color="2C5F8A"
)

sub_heading("7.4 On-Premise CapEx Summary")
make_table(
    ["Profile", "Servers CapEx", "Networking CapEx", "UPS + Racks + Misc", "TOTAL CapEx", "3-Year Depreciation\n(straight-line)", "5-Year Depreciation"],
    [
        ["P1 — Small",      "$33,600",    "$3,000",  "$4,800",   "~$41,400",    "$13,800/yr",   "$8,280/yr"],
        ["P2 — Medium",     "$126,000",   "$15,000", "$16,000",  "~$157,000",   "$52,333/yr",   "$31,400/yr"],
        ["P3 — Large",      "$327,000",   "$52,000", "$51,000",  "~$430,000",   "$143,333/yr",  "$86,000/yr"],
        ["P4 — Enterprise", "$1,191,000", "$152,000","$97,500",  "~$1,440,500", "$480,167/yr",  "$288,100/yr"],
    ],
    col_widths=[1.3, 1.2, 1.3, 1.4, 1.1, 2.1, 1.5],
    hdr_color=C_SECTION
)

sub_heading("7.5 Monthly OPEX — Colocation Model (UK London DC)")
body("Assumes colocation in a UK Tier 3 datacenter (London), PUE 1.3, commercial power at $0.15/kWh (£0.12/kWh). "
     "Maintenance included in server price for years 1–3 (Dell ProSupport NBD); post-warranty years 4+ at 12% per annum.")

make_table(
    ["OPEX Item", "P1 Small", "P2 Medium", "P3 Large", "P4 Enterprise", "Notes"],
    [
        ["Power (servers + PUE 1.3)",    "$120/mo",   "$320/mo",   "$610/mo",    "$2,100/mo",  "3×280W | 6×380W | 9×480W | 18×700W + switches + storage"],
        ["Colocation rack rent",          "$600/mo",   "$900/mo",   "$1,750/mo",  "$4,000/mo",  "Half-rack | 1 full rack | 2 racks | 5 racks (London market rates)"],
        ["Internet bandwidth (dedicated)","$500/mo",   "$700/mo",   "$1,500/mo",  "$3,500/mo",  "100 Mbps | 200 Mbps | 1 Gbps | 10 Gbps leased line (UK pricing)"],
        ["Hardware maintenance (yr1–3)", "$0/mo",     "$0/mo",     "$0/mo",      "$0/mo",      "Included in Dell ProSupport 3-year with server purchase"],
        ["Hardware maintenance (yr4+)",  "$415/mo",   "$1,570/mo", "$4,300/mo",  "$14,405/mo", "12% p.a. of CapEx / 12 months. Extended warranty or time + materials"],
        ["**TOTAL OPEX — Yrs 1–3**",     "**$1,220/mo**","**$1,920/mo**","**$3,860/mo**","**$9,600/mo**","Warranty period; no maintenance contract line"],
        ["**TOTAL OPEX — Yrs 4–5+**",    "**$1,635/mo**","**$3,490/mo**","**$8,160/mo**","**$24,005/mo**","Post-warranty; maintenance contract added"],
    ],
    col_widths=[2.3, 1.0, 1.0, 1.0, 1.3, 2.7],
    hdr_color=C_SECTION
)

note_box(
    "Own-Datacenter variant (no colo): If the EMI client already owns a datacenter, remove the colo "
    "rack-rent line. Replace the maintenance contract cost with an in-house operations staff allocation "
    "(recommended: 0.1–0.25 FTE for P1/P2; 0.5 FTE for P3; 1.0 FTE for P4). "
    "At UK loaded staff cost ~£100K/yr: P1 own-DC OPEX drops to ~$870/mo (yr1–3); P4 to ~$17,100/mo. "
    "Own-DC OPEX is 20–30% lower than colo but still typically higher than reserved AWS.",
    label="OWN-DATACENTER NOTE", color="FFF8E1"
)

# ════════════════════════════════════════════════════════════════════════════
# SECTION 8 — Cloud vs On-Premise TCO Comparison
# ════════════════════════════════════════════════════════════════════════════

section_heading("SECTION 8 — Cloud vs On-Premise: Total Cost of Ownership Comparison")

body("This section compares 1-year, 3-year, 5-year, and 7-year TCO across three deployment scenarios "
     "for each customer profile. All costs in USD. Cloud figures use MID pricing (1-year reserved instances).")

sub_heading("8.1 TCO Comparison — P1 Small EMI (Silver)")
make_table(
    ["Cost Element", "Cloud — 1yr RI\n(MID)", "On-Prem Colo", "On-Prem Own DC"],
    [
        ["CapEx (hardware)",        "$0",         "$41,400",    "$41,400"],
        ["OPEX — Year 1",           "$19,200",    "$14,640",    "$10,440"],
        ["OPEX — Year 2",           "$19,200",    "$14,640",    "$10,440"],
        ["OPEX — Year 3",           "$19,200",    "$14,640",    "$10,440"],
        ["**3-Year TCO**",          "**$57,600**","**$85,320**","**$72,720**"],
        ["OPEX — Year 4",           "$19,200",    "$19,620",    "$15,420"],
        ["OPEX — Year 5",           "$19,200",    "$19,620",    "$15,420"],
        ["**5-Year TCO**",          "**$96,000**","**$124,560**","**$103,560**"],
        ["Hardware refresh (yr 5)", "$0",         "$20,700",    "$20,700"],
        ["OPEX — Year 6",           "$19,200",    "$19,620",    "$15,420"],
        ["OPEX — Year 7",           "$19,200",    "$19,620",    "$15,420"],
        ["**7-Year TCO**",          "**$134,400**","**$184,500**","**$154,500**"],
        ["Cloud saving vs Colo",    "—",          "-27% (3yr)  -23% (5yr)  -27% (7yr)", "—"],
    ],
    col_widths=[2.0, 1.8, 1.8, 1.8],
    hdr_color=C_HDR_BG
)

sub_heading("8.2 TCO Comparison — P2 Medium EMI (Gold)")
make_table(
    ["Cost Element", "Cloud — 1yr RI\n(MID)", "On-Prem Colo", "On-Prem Own DC"],
    [
        ["CapEx (hardware)",        "$0",          "$157,000",   "$157,000"],
        ["OPEX — Year 1",           "$30,000",     "$23,040",    "$16,440"],
        ["OPEX — Year 2",           "$30,000",     "$23,040",    "$16,440"],
        ["OPEX — Year 3",           "$30,000",     "$23,040",    "$16,440"],
        ["**3-Year TCO**",          "**$90,000**", "**$226,120**","**$206,320**"],
        ["OPEX — Year 4",           "$30,000",     "$41,880",    "$35,280"],
        ["OPEX — Year 5",           "$30,000",     "$41,880",    "$35,280"],
        ["**5-Year TCO**",          "**$150,000**","**$309,880**","**$276,880**"],
        ["Hardware refresh (yr 5)", "$0",           "$78,500",    "$78,500"],
        ["OPEX — Year 6",           "$30,000",     "$41,880",    "$35,280"],
        ["OPEX — Year 7",           "$30,000",     "$41,880",    "$35,280"],
        ["**7-Year TCO**",          "**$210,000**","**$472,140**","**$425,940**"],
        ["Cloud saving vs Colo",    "—",           "-60% (3yr)  -52% (5yr)  -56% (7yr)", "—"],
    ],
    col_widths=[2.0, 1.8, 1.8, 1.8],
    hdr_color=C_HDR_BG
)

sub_heading("8.3 TCO Comparison — P3 Large EMI (Platinum)")
make_table(
    ["Cost Element", "Cloud — 1yr RI\n(MID)", "On-Prem Colo", "On-Prem Own DC"],
    [
        ["CapEx (hardware)",        "$0",           "$430,000",    "$430,000"],
        ["OPEX — Year 1",           "$71,400",      "$46,320",     "$32,520"],
        ["OPEX — Year 2",           "$71,400",      "$46,320",     "$32,520"],
        ["OPEX — Year 3",           "$71,400",      "$46,320",     "$32,520"],
        ["**3-Year TCO**",          "**$214,200**", "**$568,960**","**$527,560**"],
        ["OPEX — Year 4",           "$71,400",      "$97,920",     "$84,120"],
        ["OPEX — Year 5",           "$71,400",      "$97,920",     "$84,120"],
        ["**5-Year TCO**",          "**$357,000**", "**$764,800**","**$695,800**"],
        ["Hardware refresh (yr 5)", "$0",            "$215,000",    "$215,000"],
        ["OPEX — Year 6",           "$71,400",      "$97,920",     "$84,120"],
        ["OPEX — Year 7",           "$71,400",      "$97,920",     "$84,120"],
        ["**7-Year TCO**",          "**$499,800**", "**$1,175,640**","**$1,079,160**"],
        ["Cloud saving vs Colo",    "—",            "-62% (3yr)  -53% (5yr)  -57% (7yr)", "—"],
    ],
    col_widths=[2.0, 1.8, 1.8, 1.8],
    hdr_color=C_HDR_BG
)

sub_heading("8.4 TCO Comparison — P4 Enterprise EMI (Platinum)")
make_table(
    ["Cost Element", "Cloud — 1yr RI\n(MID)", "On-Prem Colo", "On-Prem Own DC"],
    [
        ["CapEx (hardware)",        "$0",              "$1,440,500",   "$1,440,500"],
        ["OPEX — Year 1",           "$184,800",        "$115,200",     "$81,600"],
        ["OPEX — Year 2",           "$184,800",        "$115,200",     "$81,600"],
        ["OPEX — Year 3",           "$184,800",        "$115,200",     "$81,600"],
        ["**3-Year TCO**",          "**$554,400**",    "**$1,786,100**","**$1,685,300**"],
        ["OPEX — Year 4",           "$184,800",        "$288,060",     "$254,460"],
        ["OPEX — Year 5",           "$184,800",        "$288,060",     "$254,460"],
        ["**5-Year TCO**",          "**$924,000**",    "**$2,362,220**","**$2,194,220**"],
        ["Hardware refresh (yr 5)", "$0",               "$720,250",     "$720,250"],
        ["OPEX — Year 6",           "$184,800",        "$288,060",     "$254,460"],
        ["OPEX — Year 7",           "$184,800",        "$288,060",     "$254,460"],
        ["**7-Year TCO**",          "**$1,293,600**",  "**$3,658,590**","**$3,423,390**"],
        ["Cloud saving vs Colo",    "—",               "-69% (3yr)  -61% (5yr)  -65% (7yr)", "—"],
    ],
    col_widths=[2.0, 1.8, 1.8, 1.8],
    hdr_color=C_HDR_BG
)

sub_heading("8.5 All-Profile TCO Summary (5-Year, Mid-Range)")
make_table(
    ["Profile", "Cloud MID\n5-Year TCO", "On-Prem Colo\n5-Year TCO", "On-Prem Own DC\n5-Year TCO", "Cloud Saving\nvs Colo (5yr)", "Break-Even\nPoint (Colo)"],
    [
        ["P1 — Small (Silver)",      "$96,000",    "$124,560",   "$103,560",   "$28,560 (23%)",   "Never — cloud always cheaper"],
        ["P2 — Medium (Gold)",       "$150,000",   "$309,880",   "$276,880",   "$159,880 (52%)",  "Never — cloud always cheaper"],
        ["P3 — Large (Platinum)",    "$357,000",   "$764,800",   "$695,800",   "$407,800 (53%)",  "Never (HW refresh restarts cycle)"],
        ["P4 — Enterprise (Plat.)",  "$924,000",   "$2,362,220", "$2,194,220", "$1,438,220 (61%)","Never (maintenance dominates)"],
    ],
    col_widths=[1.7, 1.4, 1.4, 1.4, 1.4, 2.0],
    hdr_color=C_SECTION
)

note_box(
    "Key finding: AWS Cloud (1-year Reserved Instances) is 23–69% cheaper than colocation on-premise "
    "across ALL profiles at the 5-year horizon. The dominant cost drivers making on-premise expensive are: "
    "(1) hardware CapEx upfront, (2) post-warranty maintenance contracts (12% p.a.), and (3) London "
    "colocation rack rent ($600–$4,000/mo). Even with an own datacenter (no rack rent), cloud remains "
    "cheaper because of managed service efficiency (RDS, MSK, ElastiCache) vs self-managed operations overhead.",
    label="KEY FINDING", color="FFEBEE"
)

sub_heading("8.6 When On-Premise IS the Right Choice")
make_table(
    ["Justification", "Condition", "Applicable Profile", "Recommendation"],
    [
        ["Data sovereignty / regulatory",
         "FCA or client board mandates that no data may leave client-owned physical infrastructure (not just UK-region cloud)",
         "All profiles",
         "Deploy on-premise in client-owned DC. Use cloud for non-PII workloads (CI/CD, monitoring) only. "
         "Accept higher TCO as compliance cost."],
        ["Existing underutilised DC capacity",
         "Client already owns a datacenter with unused rack space, power, and cooling headroom",
         "P2–P4",
         "Marginal cost = servers only (no rack rent, no new power infrastructure). "
         "Negotiate maintenance into existing DC contract. TCO may be competitive with cloud."],
        ["In-house infrastructure team",
         "Client has a full-time infrastructure/operations team already staffed (not charged back to this project)",
         "P3–P4",
         "Remove maintenance contract; use in-house team for on-prem operations. "
         "Post-year-3 OPEX drops significantly. May approach cloud TCO at P4 scale over 7 years."],
        ["Air-gapped compliance requirement",
         "Client processes classified data requiring air-gapped network (rare for EMIs but exists for some defence-sector payment processors)",
         "All profiles",
         "On-premise is the only option. No cost comparison needed — it is the only viable path."],
        ["Latency-critical HFT integration",
         "The EMI has a co-located trading desk requiring sub-millisecond latency to the platform",
         "P3–P4",
         "Not applicable to TSG 360 EMI (batch reconciliation is not latency-sensitive). "
         "Safeguarding breach alert (90 sec SLA) is not time-critical enough to justify on-prem over cloud."],
        ["Cloud vendor lock-in avoidance",
         "Client board policy prohibits long-term cloud commitment",
         "All profiles",
         "On-premise with open-source stack (Kafka, PostgreSQL, Kubernetes) has zero lock-in. "
         "However: same open-source stack runs identically on AWS — no AWS-proprietary services are used in the application layer. Only RDS/MSK/ElastiCache are AWS-specific; these are swappable with self-managed equivalents."],
    ],
    col_widths=[1.5, 2.1, 1.2, 2.8],
    hdr_color=C_SECTION
)

sub_heading("8.7 Deployment Decision Matrix")
make_table(
    ["Decision Factor", "Cloud (AWS)", "On-Prem Colo", "On-Prem Own DC"],
    [
        ["5-year TCO (all profiles)",              "BEST",    "WORST",   "MID"],
        ["Initial cash outlay (CapEx)",            "BEST ($0)","WORST",   "WORST"],
        ["Data sovereignty guarantee",             "GOOD (UK region + VPC)", "BEST (physical control)", "BEST"],
        ["Time to first deployment",               "BEST (45 min per architecture)", "WORST (hardware lead time 4–8 wks)", "WORST"],
        ["Scaling flexibility (HPA + spot)",       "BEST (instant)",    "POOR (manual hardware order)", "POOR"],
        ["Managed service operations burden",      "BEST (zero)",        "HIGH",    "HIGH"],
        ["Audit trail for FCA (physical access)",  "GOOD (CloudTrail)",  "BEST",    "BEST"],
        ["Disaster recovery (multi-region)",       "BEST (AWS regions)", "POOR",    "POOR"],
        ["Hardware obsolescence risk",             "NONE",               "HIGH (5yr refresh)", "HIGH"],
        ["Internet reliability / DDoS",            "BEST (Cloudflare + AWS Shield)", "CLIENT-MANAGED", "CLIENT-MANAGED"],
        ["Compliance with FCA PS25/12",            "FULLY SUPPORTED",    "FULLY SUPPORTED", "FULLY SUPPORTED"],
        ["Open source freedom (no lock-in)",       "HIGH",               "MAXIMUM", "MAXIMUM"],
        ["Staff / expertise requirement",          "LOW (SEQATO manages)", "HIGH",   "HIGH"],
        ["OVERALL RECOMMENDATION",                 "PREFERRED for most EMIs", "Regulatory/sovereignty cases only", "Existing DC with in-house ops only"],
    ],
    col_widths=[2.5, 1.8, 1.8, 1.8],
    hdr_color=C_SECTION
)

spacer(6)

# ────────────────────────────────────────────────────────────────────────────
# Re-add closing footer
# ────────────────────────────────────────────────────────────────────────────
divider()
p_f1 = doc.add_paragraph()
p_f1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_f1.paragraph_format.space_before = Pt(8)
rf1 = p_f1.add_run("Prepared by SEQATO Software Solutions  ·  TSG 360 EMI Platform  ·  April 2026  ·  CONFIDENTIAL")
rf1.font.size = Pt(8); rf1.font.italic = True
rf1.font.color.rgb = RGBColor.from_string("999999")
p_f2 = doc.add_paragraph()
p_f2.alignment = WD_ALIGN_PARAGRAPH.CENTER
rf2 = p_f2.add_run(
    "Cloud pricing: AWS eu-west-2 on-demand Q1 2026.  "
    "On-premise pricing: Dell PowerEdge list price Q1 2026; actual pricing subject to negotiation.  "
    "All figures indicative — contact SEQATO DevOps for a client-specific model."
)
rf2.font.size = Pt(8); rf2.font.italic = True
rf2.font.color.rgb = RGBColor.from_string("999999")

# ── Save ──────────────────────────────────────────────────────────────────────
os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.save(OUT)
print(f"Saved: {OUT}")
