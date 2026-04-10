"""
Master document generator for SEQATO — TSG 360 EMI Development Partner Proposal
Compiles all 10 sections into a single professionally formatted Word document.
"""
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import copy

# ── Colour palette ────────────────────────────────────────────────────────────
C_DARK      = RGBColor(0x1e, 0x1e, 0x1e)
C_BLUE      = RGBColor(0x1e, 0x6a, 0xc2)
C_PURPLE    = RGBColor(0x70, 0x48, 0xe8)
C_GREEN     = RGBColor(0x2f, 0x9e, 0x44)
C_ORANGE    = RGBColor(0xe8, 0x59, 0x0c)
C_RED       = RGBColor(0xc9, 0x2a, 0x2a)
C_TEAL      = RGBColor(0x0c, 0x85, 0x99)
C_GREY      = RGBColor(0x86, 0x8e, 0x96)
C_WHITE     = RGBColor(0xff, 0xff, 0xff)
C_HDR_BG    = RGBColor(0x1e, 0x6a, 0xc2)   # table header background
C_ROW_ALT   = RGBColor(0xf0, 0xf4, 0xfa)   # alternate row tint

# ── Document setup ────────────────────────────────────────────────────────────
doc = Document()
for section in doc.sections:
    section.top_margin    = Inches(0.9)
    section.bottom_margin = Inches(0.9)
    section.left_margin   = Inches(1.1)
    section.right_margin  = Inches(1.1)

# ── Helper: set cell background colour ───────────────────────────────────────
def set_cell_bg(cell, rgb: RGBColor):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement("w:shd")
    hex_val = f"{rgb[0]:02X}{rgb[1]:02X}{rgb[2]:02X}"
    shd.set(qn("w:val"),   "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"),  hex_val)
    tcPr.append(shd)

# ── Helper: set cell borders ─────────────────────────────────────────────────
def set_cell_border(cell, color="CCCCCC", sz="4"):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"),   "single")
        el.set(qn("w:sz"),    sz)
        el.set(qn("w:color"), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)

# ── Helper: paragraph ─────────────────────────────────────────────────────────
def para(doc, txt, size=11, bold=False, italic=False, color=None, space_after=6, align=None):
    p = doc.add_paragraph()
    r = p.add_run(txt)
    r.bold   = bold
    r.italic = italic
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = color
    p.paragraph_format.space_after  = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    if align:
        p.alignment = align
    return p

# ── Helper: section heading ───────────────────────────────────────────────────
def section_heading(doc, number, title, color=C_BLUE):
    """Big section heading with coloured number badge."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after  = Pt(4)
    # Section number
    rn = p.add_run(f"Section {number}  ")
    rn.bold = True
    rn.font.size  = Pt(9)
    rn.font.color.rgb = C_GREY
    # Title
    rt = p.add_run(title)
    rt.bold = True
    rt.font.size  = Pt(18)
    rt.font.color.rgb = color
    return p

# ── Helper: sub-heading ───────────────────────────────────────────────────────
def sub_heading(doc, txt, color=C_BLUE, size=13, space_before=10):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after  = Pt(3)
    r = p.add_run(txt)
    r.bold = True
    r.font.size  = Pt(size)
    r.font.color.rgb = color
    return p

# ── Helper: body paragraph ────────────────────────────────────────────────────
def body(doc, txt, size=10.5):
    p = doc.add_paragraph()
    r = p.add_run(txt)
    r.font.size = Pt(size)
    p.paragraph_format.space_after  = Pt(6)
    p.paragraph_format.space_before = Pt(0)
    return p

# ── Helper: labelled paragraph (bold label + normal text) ─────────────────────
def labeled(doc, label, text, size=10.5):
    p = doc.add_paragraph()
    rl = p.add_run(label)
    rl.bold = True
    rl.font.size = Pt(size)
    rt = p.add_run(text)
    rt.font.size = Pt(size)
    p.paragraph_format.space_after  = Pt(5)
    p.paragraph_format.space_before = Pt(0)
    return p

# ── Helper: note / italic ─────────────────────────────────────────────────────
def note(doc, txt, size=9.5):
    p = doc.add_paragraph()
    r = p.add_run(txt)
    r.italic = True
    r.font.size  = Pt(size)
    r.font.color.rgb = C_GREY
    p.paragraph_format.space_after = Pt(4)
    return p

# ── Helper: divider rule ──────────────────────────────────────────────────────
def divider(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(6)
    pPr  = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bot  = OxmlElement("w:bottom")
    bot.set(qn("w:val"),   "single")
    bot.set(qn("w:sz"),    "4")
    bot.set(qn("w:color"), "DDDDDD")
    pBdr.append(bot)
    pPr.append(pBdr)
    return p

# ── Helper: page break ─────────────────────────────────────────────────────────
def page_break(doc):
    doc.add_page_break()

# ── Helper: professional table ────────────────────────────────────────────────
def make_table(doc, headers, rows, col_widths=None):
    """
    headers: list of str
    rows: list of list of str
    col_widths: optional list of Inches values
    """
    n_cols = len(headers)
    t = doc.add_table(rows=1 + len(rows), cols=n_cols)
    t.style = "Table Grid"

    # Header row
    hdr_cells = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        set_cell_bg(hdr_cells[i], C_HDR_BG)
        set_cell_border(hdr_cells[i], color="1E6AC2")
        for p in hdr_cells[i].paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size  = Pt(9.5)
                r.font.color.rgb = C_WHITE
        hdr_cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    # Data rows
    for ridx, row_data in enumerate(rows):
        row_cells = t.rows[ridx + 1].cells
        alt = (ridx % 2 == 1)
        for cidx, val in enumerate(row_data):
            row_cells[cidx].text = val
            if alt:
                set_cell_bg(row_cells[cidx], C_ROW_ALT)
            set_cell_border(row_cells[cidx], color="BBCCE0")
            for p in row_cells[cidx].paragraphs:
                for r in p.runs:
                    r.font.size = Pt(9.5)
            row_cells[cidx].vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    # Column widths
    if col_widths:
        for row in t.rows:
            for cidx, w in enumerate(col_widths):
                row.cells[cidx].width = w

    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t


# ══════════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════════════════
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(100)
r = p.add_run("SEQATO Software Solutions")
r.bold = True
r.font.size  = Pt(15)
r.font.color.rgb = C_GREY

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
p2.paragraph_format.space_before = Pt(30)
r2 = p2.add_run("Development Partner Proposal")
r2.bold = True
r2.font.size  = Pt(30)
r2.font.color.rgb = C_DARK

p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
p3.paragraph_format.space_before = Pt(12)
r3 = p3.add_run("TSG 360 EMI Platform")
r3.bold = True
r3.font.size  = Pt(22)
r3.font.color.rgb = C_BLUE

# Decorative line
div_p = doc.add_paragraph()
div_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
div_p.paragraph_format.space_before = Pt(20)
rd = div_p.add_run("─────────────────────────────────────────")
rd.font.color.rgb = C_BLUE
rd.font.size = Pt(12)

for label, val in [
    ("Submitted by:", "SEQATO Software Solutions"),
    ("Submitted to:", "TSG"),
    ("Date:", "April 2026  (Revised — incorporating prototype demo feedback)"),
    ("Original Submission:", "30th March 2026"),
    ("Classification:", "CONFIDENTIAL"),
]:
    pp = doc.add_paragraph()
    pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pp.paragraph_format.space_before = Pt(8)
    rl = pp.add_run(f"{label}  ")
    rl.bold = True
    rl.font.size = Pt(11)
    rv = pp.add_run(val)
    rv.font.size = Pt(11)
    rv.font.color.rgb = C_DARK

page_break(doc)

# ══════════════════════════════════════════════════════════════════════════════
# TABLE OF CONTENTS PAGE
# ══════════════════════════════════════════════════════════════════════════════
sub_heading(doc, "Table of Contents", C_BLUE, size=18, space_before=0)
divider(doc)
doc.add_paragraph()

toc_items = [
    ("Section 1",  "Key Design Principles",              "1-page overview of the 7 core engineering principles"),
    ("Section 2",  "Security Assurance",                 "6-domain security control framework mapped to FCA obligations"),
    ("Section 3",  "Testing Strategy",                   "5-level testing approach with coverage targets and ownership"),
    ("Section 4",  "Deployment Strategy",                "Cloud-agnostic Kubernetes CI/CD with Blue-Green & Canary"),
    ("Section 5",  "Non-Functional Requirements",        "7 dimensions: performance, availability, scalability, security, auditability, maintainability, usability"),
    ("Section 6",  "Design Components",                  "7-layer architecture with Excalidraw diagrams"),
    ("Section 7",  "Data Flow Diagram",                  "Swimlane DFD: transaction lifecycle & merchant onboarding"),
    ("Section 8",  "End-to-End Architecture Diagram",    "Mid-level platform architecture diagram + component tables"),
    ("Section 9",  "Tech Stack Details",                 "47 vetted open source components across 7 layers"),
    ("Section 10", "Development Timeline",               "Phase 1–3 delivery plan + 12-person team + risk register"),
]

for num, title, desc in toc_items:
    p_toc = doc.add_paragraph()
    p_toc.paragraph_format.space_before = Pt(6)
    p_toc.paragraph_format.space_after  = Pt(2)
    rn = p_toc.add_run(f"{num}  ")
    rn.bold = True
    rn.font.size  = Pt(11)
    rn.font.color.rgb = C_BLUE
    rt = p_toc.add_run(f"{title}")
    rt.bold = True
    rt.font.size = Pt(11)
    rd2 = p_toc.add_run(f"\n          {desc}")
    rd2.font.size  = Pt(9.5)
    rd2.font.color.rgb = C_GREY
    rd2.italic = True

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — KEY DESIGN PRINCIPLES
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "1", "Key Design Principles", C_BLUE)
divider(doc)
body(doc,
    "The TSG 360 EMI platform operates in a regulated financial environment where errors carry "
    "legal, financial, and reputational consequences. The following design principles govern every "
    "architectural and engineering decision — ensuring the system is not only technically robust "
    "but inherently compliant by design.")
doc.add_paragraph()

principles = [
    ("1. Security by Design",
     "Security is not a layer added at the end — it is embedded into every component from the first "
     "line of code. All data in transit is encrypted using TLS 1.3, all data at rest is encrypted using "
     "AES-256, and access to every resource is governed by role-based access control (RBAC). Threat "
     "modelling is conducted at the architecture stage, not as an afterthought."),
    ("2. Regulatory Compliance as Architecture",
     "PS25/12 compliance requirements are treated as first-class architectural constraints, not features "
     "to be added later. Daily safeguarding reconciliations, FCA reporting workflows, and audit evidence "
     "generation are built directly into the data model and system workflows — ensuring the platform is "
     "compliant by default, not by configuration."),
    ("3. Event-Driven, Audit-First",
     "Every significant action in the system — a transaction, a reconciliation run, a risk score change, "
     "a policy update — is recorded as an immutable event. This event log forms the foundation of the FCA "
     "audit trail, ensuring that every decision made by the platform can be traced, explained, and evidenced. "
     "Nothing is silently overwritten."),
    ("4. Data Integrity & Accuracy",
     "Financial data demands absolute precision. The platform enforces strict data validation at every "
     "system boundary, uses ACID-compliant database transactions to prevent partial writes, and applies "
     "idempotency controls to ensure that duplicate events never corrupt financial records. "
     "Correctness is non-negotiable."),
    ("5. Resilience & High Availability",
     "No single point of failure is permitted in the production architecture. The platform is designed "
     "for active-active redundancy across availability zones, with automatic failover, circuit breakers "
     "on all external integrations, and graceful degradation — so that a failure in one module does not "
     "cascade to others."),
    ("6. Modularity & Separation of Concerns",
     "Each module of the platform is designed as an independent, loosely coupled unit with well-defined "
     "interfaces. Individual modules can be tested, deployed, updated, and scaled independently without "
     "affecting the rest of the system. This allows PS25/12 features to be prioritised and delivered "
     "first without blocking other modules."),
    ("7. Scalability by Default",
     "The platform is designed to scale horizontally from day one — not retrofitted for scale later. "
     "Stateless services, event-driven processing, and database read/write separation ensure the system "
     "can grow from a handful of EMI clients to thousands without architectural changes."),
]

for title_p, text_p in principles:
    labeled(doc, f"{title_p}  —  ", text_p)

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — SECURITY ASSURANCE
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "2", "Security Assurance", C_RED)
divider(doc)
body(doc,
    "As a regulated FCA platform handling customer funds, safeguarding accounts, and sensitive financial "
    "data, TSG 360 EMI requires a comprehensive, multi-layered security posture. The controls below are "
    "structured across six risk domains, each mapped to its regulatory or compliance obligation.")
doc.add_paragraph()

# Domain 1
sub_heading(doc, "1. Data Security & Encryption", C_RED)
note(doc, "Regulatory anchor: FCA PS25/12 — Enhanced Books & Records; GDPR — Data Protection by Design")
make_table(doc,
    ["Control", "Implementation"],
    [
        ["Encryption in transit",  "TLS 1.3 enforced on all API calls, inter-service communication, and external integrations"],
        ["Encryption at rest",     "AES-256 encryption on all database storage, backups, and file storage"],
        ["Data masking",           "PII and financial data masked in all non-production environments (dev, test, UAT)"],
        ["Tokenisation",           "Sensitive identifiers tokenised — raw values never stored in the application layer"],
        ["Key management",         "Encryption keys managed via HashiCorp Vault; keys rotated on a defined schedule"],
        ["Data residency",         "All customer and financial data stored within UK/EEA boundaries"],
    ],
    [Inches(2.2), Inches(4.3)]
)

# Domain 2
sub_heading(doc, "2. Identity & Access Control", C_RED)
note(doc, "Regulatory anchor: FCA PS25/12 — Governance & Oversight; FCA SYSC — Systems and Controls")
make_table(doc,
    ["Control", "Implementation"],
    [
        ["Role-Based Access Control (RBAC)",   "Every user, service, and API key is granted minimum privilege — no broad admin access"],
        ["Multi-Factor Authentication (MFA)",  "MFA enforced for all human users accessing the platform, including administrators"],
        ["OAuth 2.0 / OpenID Connect",         "Industry-standard authentication for all user and service-to-service calls"],
        ["Session management",                 "Short-lived tokens with automatic expiry; sessions invalidated on logout or inactivity"],
        ["Privileged access control",          "Database and infrastructure access restricted to named individuals; all sessions logged"],
        ["Audit logging",                      "Every login, permission change, data access, and admin action logged with timestamp and identity"],
    ],
    [Inches(2.2), Inches(4.3)]
)

# Domain 3
sub_heading(doc, "3. Application Security", C_RED)
note(doc, "Regulatory anchor: FCA PS25/12 — Safeguarding Integrity; OWASP Top 10")
make_table(doc,
    ["Control", "Implementation"],
    [
        ["Secure coding standards",   "OWASP Top 10 used as the baseline coding standard across all development teams"],
        ["Input validation",          "All user input and external data validated and sanitised at system boundaries"],
        ["SQL injection prevention",  "Parameterised queries and ORM frameworks enforced; no dynamic SQL construction"],
        ["XSS / CSRF protection",     "Output encoding enforced on all UI layers; CSRF tokens on all state-changing requests"],
        ["Dependency scanning",       "All third-party libraries scanned for known CVEs in the CI/CD pipeline on every build"],
        ["SAST",                      "Automated static code analysis in CI/CD catches security vulnerabilities before merge"],
        ["Secret management",         "No credentials or API keys stored in source code; all managed via secrets vault"],
    ],
    [Inches(2.2), Inches(4.3)]
)

# Domain 4
sub_heading(doc, "4. Network & Infrastructure Security", C_RED)
note(doc, "Regulatory anchor: FCA SYSC 8 — Operational Resilience; PS25/12 — Safeguarding Continuity")
make_table(doc,
    ["Control", "Implementation"],
    [
        ["Network segmentation",       "Application, data, and management layers in separate network segments"],
        ["API Gateway",                "All external traffic routed through Kong Gateway with rate limiting and DDoS protection"],
        ["Web Application Firewall",   "WAF deployed in front of all public-facing endpoints to block malicious traffic"],
        ["Intrusion Detection",        "Network-level monitoring for anomalous traffic patterns"],
        ["VPN / Private connectivity", "All administrative production access via VPN; no direct public SSH access"],
        ["Infrastructure hardening",   "Servers built from hardened base images; unnecessary ports and services removed"],
    ],
    [Inches(2.2), Inches(4.3)]
)

# Domain 5
sub_heading(doc, "5. Vulnerability Assessment & Penetration Testing (VAPT)", C_RED)
note(doc, "Regulatory anchor: FCA PS25/12 — Audit Readiness; FCA SYSC — Technology Risk")
make_table(doc,
    ["Control", "Implementation"],
    [
        ["Continuous automated scanning",    "DAST + dependency scanning runs automatically on every CI/CD pipeline execution"],
        ["Pre-UAT penetration test",         "Formal external VAPT by an independent CREST-certified security firm before each UAT phase"],
        ["Pre-go-live penetration test",     "Full-scope external VAPT with all Critical/High findings remediated before any production deployment"],
        ["Annual penetration test",          "Scheduled annual VAPT of the full production platform"],
        ["Remediation SLAs",                 "Critical: 24 hours / High: 7 days / Medium: 30 days / Low: 90 days"],
        ["VAPT evidence pack",               "All reports, findings, and remediation evidence retained as part of the FCA Audit Evidence Pack"],
    ],
    [Inches(2.2), Inches(4.3)]
)

# Domain 6
sub_heading(doc, "6. Incident Response & Data Breach Management", C_RED)
note(doc, "Regulatory anchor: GDPR Article 33 — Breach Notification; FCA PS25/12 — Regulatory Reporting")
make_table(doc,
    ["Control", "Implementation"],
    [
        ["Incident response plan",       "Documented and tested playbook covering detection, containment, eradication, and recovery"],
        ["Security monitoring",          "Centralised SIEM with real-time alerting on anomalous activity"],
        ["Breach notification",          "Defined process to notify FCA and individuals within 72 hours of a confirmed data breach"],
        ["Post-incident review",         "Root cause analysis conducted after every security incident; findings fed back into controls"],
        ["Business continuity",          "Security incidents covered under the wider BCP; RTO and RPO defined per module"],
    ],
    [Inches(2.2), Inches(4.3)]
)

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — TESTING STRATEGY
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "3", "Testing Strategy", C_GREEN)
divider(doc)
body(doc,
    "Given the regulated nature of the TSG 360 EMI platform — where errors in reconciliation, "
    "safeguarding calculations, or FCA reporting carry direct legal consequences — quality assurance "
    "is treated as a first-class engineering discipline. Testing is embedded throughout the development "
    "lifecycle, with clear coverage targets, ownership, and sign-off gates at every stage.")
doc.add_paragraph()

sub_heading(doc, "Coverage Targets", C_GREEN)
make_table(doc,
    ["Module Category", "Unit Test Coverage", "Notes"],
    [
        ["PS25/12 Compliance Modules",    "90% minimum",    "Daily reconciliation, safeguarding, FCA returns, audit packs"],
        ["All other modules",             "80% minimum",    "Onboarding, risk scoring, wallet detection, governance hub"],
        ["Financial calculation logic",   "100% mandatory", "Any code computing monetary values, balances, or FCA figures"],
    ],
    [Inches(2.5), Inches(1.6), Inches(2.4)]
)
doc.add_paragraph()

testing_levels = [
    ("1. Unit Testing",
     "Owner: SEQATO Development Team  |  When: Written alongside every feature",
     "Validates the smallest testable units in complete isolation. All external calls are mocked. "
     "100% coverage is mandatory on all financial calculation logic, including safeguarding amounts, "
     "reconciliation totals, and FCA report figures.\n\n"
     "Tooling: JUnit / Jest, Mockito, coverage reports enforced in CI/CD pipeline.",
     C_GREEN),
    ("2. Integration Testing",
     "Owner: SEQATO Development Team  |  When: After each module is feature-complete",
     "Validates that components work correctly together — including real database interactions, "
     "inter-service communication, and external API integrations. Covers end-to-end reconciliation "
     "flows, KYC/KYB onboarding pipelines, AML event chains, and payment scheme ingestion.\n\n"
     "Tooling: TestContainers (real database in test), WireMock (external API simulation), "
     "Postman/Newman for API contract testing.",
     C_GREEN),
    ("3. Functional Testing",
     "Owner: SEQATO QA Team  |  When: After integration testing passes",
     "Validates the platform against defined business requirements from a user perspective. Covers "
     "PS25/12 workflows, safeguarding breach predictor alerts, merchant risk scoring, onboarding "
     "outcomes, role-based access, and negative scenarios.\n\n"
     "Tooling: Cucumber / BDD framework — test cases written in plain English.",
     C_GREEN),
    ("4. System Integration Testing (SIT)",
     "Owner: SEQATO (full ownership)  |  When: In the dedicated SIT environment",
     "SEQATO's final quality gate before handover. Validates the complete integrated platform as "
     "a whole — full end-to-end journeys, cross-module interactions, performance under load, data "
     "integrity, and failure scenarios.\n\n"
     "Entry criteria: All functional tests passing; no Critical/High defects open.\n"
     "Exit criteria: All SIT cases executed; no Critical defects open.",
     C_GREEN),
    ("5. User Acceptance Testing (UAT)",
     "Owner: TSG (primary);  SEQATO (support)  |  When: After SIT sign-off",
     "TSG validates the platform against real business scenarios. SEQATO provides structured "
     "UAT test scripts, dedicated defect triage (within 4 business hours), daily defect status "
     "reports, and rapid fix cycles.\n\n"
     "Exit criteria: TSG formal sign-off; no Critical defects; all PS25/12 scenarios passed.",
     C_GREEN),
]

for level_title, meta, desc, col in testing_levels:
    sub_heading(doc, level_title, col, size=12)
    note(doc, meta)
    body(doc, desc)
    doc.add_paragraph()

sub_heading(doc, "Quality Gates Summary", C_GREEN)
make_table(doc,
    ["Gate", "Owner", "Blocks"],
    [
        ["Unit coverage threshold met",       "SEQATO Dev",  "Code merge to main"],
        ["Integration tests passing",         "SEQATO Dev",  "Feature release to QA"],
        ["Functional test sign-off",          "SEQATO QA",   "SIT entry"],
        ["SIT exit criteria met",             "SEQATO",      "UAT entry"],
        ["UAT sign-off",                      "TSG",         "Production deployment"],
    ],
    [Inches(2.8), Inches(1.5), Inches(2.2)]
)

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — DEPLOYMENT STRATEGY
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "4", "Deployment Strategy", C_ORANGE)
divider(doc)
body(doc,
    "The TSG 360 EMI platform demands a deployment strategy that prioritises zero-downtime releases, "
    "instant rollback capability, and full auditability of every change — particularly for PS25/12 "
    "compliance modules. The strategy is cloud-agnostic, regulation-aware, and fully automated "
    "up to controlled approval gates.")
doc.add_paragraph()

sub_heading(doc, "Infrastructure — Cloud-Agnostic via Kubernetes", C_ORANGE)
body(doc,
    "All platform services are containerised using Docker and orchestrated via Kubernetes, making the "
    "platform deployable on any major cloud provider (AWS EKS, Azure AKS, Google GKE) or on-premise "
    "infrastructure without architectural changes.")
make_table(doc,
    ["Benefit", "Detail"],
    [
        ["No vendor lock-in",          "Platform can be migrated between cloud providers without re-engineering"],
        ["Consistent environments",    "Identical container images promoted through Dev → SIT → UAT → Production"],
        ["Independent scaling",        "Each module scales horizontally based on its own load"],
        ["Infrastructure as Code",     "All infrastructure in Terraform and Helm charts, version-controlled alongside application code"],
    ],
    [Inches(2.0), Inches(4.5)]
)

sub_heading(doc, "PS25/12 Compliance Modules — Blue-Green Deployment", C_ORANGE)
note(doc, "Daily Reconciliation, Safeguarding Predictor, FCA Reporting, Audit Pack Generation")
body(doc,
    "Two identical production environments run in parallel — Blue (live) and Green (new release). "
    "Traffic is switched from Blue to Green in a single instant cutover. Blue remains live for a "
    "rollback window of minimum 30 minutes. If any post-deployment health check fails, traffic is "
    "switched back to Blue automatically within 60 seconds.")
doc.add_paragraph()

sub_heading(doc, "All Other Modules — Canary Deployment", C_ORANGE)
note(doc, "Onboarding, Wallet Risk Detection, Merchant Risk Analyser, Governance Hub, Upsell Analytics")
body(doc,
    "New versions released gradually: 5% → 25% → 50% → 100% traffic shift over a defined window. "
    "Key metrics monitored at each stage (error rate, latency, business event counts). If any metric "
    "breaches threshold, traffic is automatically rolled back to the previous version.")
doc.add_paragraph()

sub_heading(doc, "CI/CD Pipeline — Gated Automation", C_ORANGE)
make_table(doc,
    ["Stage", "Type", "Notes"],
    [
        ["Code Commit → Build + Unit Tests",     "Automated",    "Failure blocks merge to main branch"],
        ["Integration Tests",                    "Automated",    "Failure blocks merge to main branch"],
        ["Deploy to DEV → Functional Tests",     "Automated",    "Validates feature in DEV environment"],
        ["Deploy to SIT → SIT Test Suite",       "Automated",    "Full regression in SIT environment"],
        ["UAT Entry Approval",                   "Manual gate",  "TSG sign-off required before UAT"],
        ["Deploy to UAT → UAT (TSG-led)",        "Manual",       "Business acceptance testing by TSG"],
        ["Production Approval",                  "Manual gate",  "TSG final sign-off before production"],
        ["Deploy to Production",                 "Automated",    "Blue-Green or Canary per module type"],
        ["Post-Deploy Health Checks",            "Automated",    "Auto-rollback if failure within 5 minutes"],
    ],
    [Inches(2.8), Inches(1.3), Inches(2.4)]
)

sub_heading(doc, "Environment Strategy", C_ORANGE)
make_table(doc,
    ["Environment", "Purpose", "Data", "Access"],
    [
        ["Development", "Active development, feature branches",      "Synthetic test data",         "SEQATO Dev team"],
        ["SIT",         "End-to-end system integration testing",      "Masked production-like data", "SEQATO QA team"],
        ["UAT",         "Business acceptance testing",                "TSG-provided test data",      "TSG + SEQATO support"],
        ["Production",  "Live platform",                              "Real customer data",          "Restricted, audited access only"],
    ],
    [Inches(1.2), Inches(2.2), Inches(1.8), Inches(1.3)]
)

sub_heading(doc, "Disaster Recovery", C_ORANGE)
make_table(doc,
    ["Metric", "Target"],
    [
        ["RTO — PS25/12 modules",     "< 1 hour"],
        ["RTO — all other modules",   "< 4 hours"],
        ["RPO",                       "< 15 minutes (continuous database replication to standby)"],
        ["Database backups",          "Automated daily backups retained for 90 days; point-in-time recovery enabled"],
        ["DR testing",                "Full failover test every 6 months; results documented for FCA audit"],
    ],
    [Inches(2.5), Inches(4.0)]
)

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 5 — NON-FUNCTIONAL REQUIREMENTS
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "5", "Non-Functional Requirements", C_PURPLE)
divider(doc)
body(doc,
    "Non-functional requirements define the quality characteristics the TSG 360 EMI platform must meet. "
    "For a regulated FCA platform, NFRs are not aspirational targets — they are binding commitments that "
    "underpin the platform's ability to meet its PS25/12 obligations and serve EMI clients reliably.")
doc.add_paragraph()

sub_heading(doc, "1. Performance", C_PURPLE)
make_table(doc,
    ["Operation Type", "Examples", "Target"],
    [
        ["Real-time APIs",     "Safeguarding breach alerts, fraud detection, risk score queries",    "P95 < 500ms"],
        ["Standard APIs",      "Onboarding status, dashboard data, merchant profiles",              "P95 < 1 second"],
        ["Transactional writes","Transaction ingestion, reconciliation entries, event logging",      "P99 < 2 seconds"],
        ["Batch processing",   "Overnight reconciliation, monthly FCA return, audit pack",           "100,000 transactions/hour minimum"],
        ["Report generation",  "On-demand FCA reports, safeguarding summaries",                     "< 30 seconds for 30 days of data"],
    ],
    [Inches(1.8), Inches(2.8), Inches(1.9)]
)

sub_heading(doc, "2. Availability", C_PURPLE)
make_table(doc,
    ["Metric", "Target"],
    [
        ["Platform availability (overall)",   "99.95%  (~4.4 hours downtime per year)"],
        ["PS25/12 compliance modules",        "99.95%  — daily reconciliation must not be missed"],
        ["Planned maintenance windows",       "Outside UK business hours; 5 business days minimum notice to TSG"],
        ["Unplanned downtime recovery",       "PS25/12 modules: RTO < 1 hour;  All others: RTO < 4 hours"],
        ["Health check monitoring",           "Continuous, 24/7 — automated alerts within 60 seconds of degradation"],
    ],
    [Inches(2.8), Inches(3.7)]
)

sub_heading(doc, "3. Scalability", C_PURPLE)
make_table(doc,
    ["Dimension", "Requirement"],
    [
        ["EMI client tenants",      "Platform supports up to 500 concurrent EMI clients without architectural changes"],
        ["Transaction volume",      "1 million transactions per day per tenant at peak"],
        ["Concurrent users",        "500 concurrent active users per tenant without performance degradation"],
        ["Data growth",             "Designed to hold 5 years of transaction history without re-architecture"],
        ["Horizontal scaling",      "All services scale horizontally — adding instances, not bigger servers"],
        ["Auto-scaling",            "Kubernetes HPA configured for all stateless services; scales within 2 minutes"],
    ],
    [Inches(2.0), Inches(4.5)]
)

sub_heading(doc, "4. Security NFRs", C_PURPLE)
make_table(doc,
    ["Requirement", "Target"],
    [
        ["Authentication response",   "MFA and login flows complete within 3 seconds"],
        ["Session timeout",           "Inactive sessions expire after 15 minutes; configurable per EMI client"],
        ["Audit log retention",       "All audit events retained for minimum 7 years (FCA requirement)"],
        ["Encryption key rotation",   "Automated rotation every 90 days; zero downtime during rotation"],
        ["CVE patching SLA",          "Critical: 24 hours / High: 7 days / Medium: 30 days"],
        ["Penetration test cadence",  "Pre-go-live + annually in production"],
    ],
    [Inches(2.2), Inches(4.3)]
)

sub_heading(doc, "5. Auditability & Compliance", C_PURPLE)
make_table(doc,
    ["Requirement", "Target"],
    [
        ["Audit trail completeness",   "100% of state-changing events logged with user, timestamp, before/after values"],
        ["Log immutability",           "Audit logs write-once; no deletion or modification permitted"],
        ["FCA report accuracy",        "Zero tolerance for calculation errors in any FCA-submitted report"],
        ["Data retention",             "Financial transaction data retained for 7 years minimum"],
        ["GDPR right to erasure",      "PII erasure requests processed within 30 days"],
        ["Reconciliation timeliness",  "Daily safeguarding reconciliation completed and available by 06:00 UK time"],
    ],
    [Inches(2.2), Inches(4.3)]
)

sub_heading(doc, "6. Maintainability", C_PURPLE)
make_table(doc,
    ["Requirement", "Target"],
    [
        ["Code coverage",              "90% unit test coverage on PS25/12 modules; 80% on all other modules"],
        ["Build time",                 "Full CI pipeline (build + test) completes within 15 minutes"],
        ["Deployment frequency",       "Platform capable of multiple production deployments per week"],
        ["MTTR",                       "Critical production defects resolved and deployed within 4 hours"],
        ["Technical debt",             "No new Critical or High SonarQube issues merged to main branch"],
        ["Monitoring coverage",        "100% of services emit health, latency, and error rate metrics"],
    ],
    [Inches(2.2), Inches(4.3)]
)

sub_heading(doc, "7. Usability & Accessibility", C_PURPLE)
make_table(doc,
    ["Requirement", "Target"],
    [
        ["Browser support",    "Latest 2 versions of Chrome, Firefox, Edge, Safari"],
        ["Responsive design",  "Usable on desktop and tablet (minimum 768px width)"],
        ["Page load time",     "Initial page load under 3 seconds on standard broadband"],
        ["Accessibility",      "WCAG 2.1 Level AA compliance for all user-facing screens"],
        ["Dashboard refresh",  "Real-time panels auto-refresh via WebSocket/SSE; manual refresh available"],
    ],
    [Inches(2.2), Inches(4.3)]
)

sub_heading(doc, "8. Non-Functional Testing (NFT) Evidence Plan", C_PURPLE)
note(doc, "NFT evidence is formally verified by TSG and may be submitted to the FCA as a compliance certificate")
make_table(doc,
    ["NFT Category", "Tests Performed", "NFT Start", "NFT Complete", "TSG Verify"],
    [
        ["Performance",        "Load test: 1M tx/day per tenant; P95 API < 500ms under load",      "Per feature post-dev", "Per feature SIT exit", "TSG signs off"],
        ["Availability",       "Failover test: kill primary node, verify auto-recovery < 60s",       "Per feature post-dev", "Per feature SIT exit", "TSG signs off"],
        ["Reconciliation SLA", "06:00 UK time delivery verified across 10 consecutive batch runs",   "Post REC-1 dev",       "Post REC-2 SIT",       "TSG signs off"],
        ["Scalability",        "Stress test to 500 concurrent EMI clients without degradation",      "Pre-production",       "Pre-go-live",          "TSG signs off"],
        ["Security",           "VAPT by CREST-certified firm; all Critical/High findings remediated","Per priority group",   "Pre-group go-live",    "TSG signs off"],
        ["Data integrity",     "Reconciliation totals verified against known reference datasets",     "Per REC module",       "Per REC SIT exit",     "TSG signs off"],
    ],
    [Inches(1.5), Inches(2.3), Inches(1.0), Inches(1.0), Inches(0.7)]
)
note(doc, "Each NFT item carries three mandatory dates in the delivery plan: NFT Start, NFT Complete, and TSG Verification date. "
          "The TSG verification date is the formal sign-off that enables production deployment.")

sub_heading(doc, "9. VAPT Schedule", C_PURPLE)
make_table(doc,
    ["VAPT Phase", "Scope", "Approx. Timing", "Exit Criteria"],
    [
        ["VAPT Pass 1 (PS25/12)", "Group 1 compliance modules — full API + application test",   "Late Apr / Early May", "0 Critical, 0 High findings open"],
        ["VAPT Pass 2 (EMI Intel)","Group 2 AI/analytics modules — focus on AI model endpoints", "Late May / Early Jun", "0 Critical, 0 High findings open"],
        ["VAPT Pass 3 (Onboarding)","Group 3 onboarding — document upload, KYC APIs, data flows","Late Jun / Early Jul", "0 Critical, 0 High findings open"],
        ["Annual Production VAPT", "Full platform scope — all modules in production",            "Annually, post go-live", "Issues tracked and remediated per SLA"],
    ],
    [Inches(1.5), Inches(2.5), Inches(1.2), Inches(1.3)]
)
note(doc, "VAPT conducted by an independent CREST-certified security firm. All reports, findings, "
          "and remediation evidence retained as part of the FCA Audit Evidence Pack.")

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 6 — DESIGN COMPONENTS
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "6", "Design Components", C_TEAL)
divider(doc)
body(doc,
    "The TSG 360 EMI platform is structured across seven architectural layers and a set of distinct "
    "feature modules. The architectural layers define the infrastructure and cross-cutting concerns; "
    "the feature modules deliver the platform's regulatory and commercial value. Each module is "
    "independently deployable, colour-coded by priority group, and equipped with SHAP-driven AI "
    "explainability where AI models are in use.")
note(doc, "Diagrams: diagrams/diagram1-layered-architecture.excalidraw  |  diagrams/diagram2-component-breakdown.excalidraw")
doc.add_paragraph()

layers = [
    ("Layer 1 — Presentation Layer", C_TEAL,
     "React 18 / TypeScript SPA built with Vite, Radix UI component library, and i18next for "
     "internationalisation (en-GB locale). Role-based rendering ensures compliance officers, risk "
     "analysts, finance teams, and administrators each see only their relevant interface. "
     "Real-time dashboard panels use WebSocket/SSE for sub-second data refresh with 'last refreshed' "
     "timestamps. Mixpanel analytics SDK embedded for feature usage tracking. "
     "All screens are audit-friendly — every user action generates an immutable log event."),
    ("Layer 2 — API Gateway Layer", C_ORANGE,
     "Kong Gateway: single entry point for all client requests. Handles authentication token validation "
     "(Keycloak/OAuth 2.0), rate limiting per client, SSL/TLS 1.3 termination, and routing to downstream "
     "services. Enforces API versioning — new module versions deploy without breaking existing integrations."),
    ("Layer 3 — Application Layer", C_GREEN,
     "Stateless REST API services built in Java 17/Spring Boot 3 (compliance/reconciliation), "
     "Python 3.11/FastAPI (AI/ML services), and Node.js 20/TypeScript (governance, analytics). "
     "Services communicate synchronously via internal REST APIs and asynchronously via Apache Kafka events. "
     "Each service is independently deployable and scales horizontally via Kubernetes HPA."),
    ("Layer 4 — Domain Services Layer", C_PURPLE,
     "The core intelligence layer. PS25/12 Compliance Engine enforces all regulatory workflows. "
     "Safeguarding Breach Predictor uses ARIMA time-series AI (Stream A) with ML enhancement (Stream D). "
     "AML Detection Engine runs graph analytics over the transaction network. KYC/KYB Engine applies "
     "AI-powered document OCR and identity extraction. Merchant Risk Analyser combines deterministic "
     "scoring with external web intelligence. All AI scores include SHAP feature attribution waterfall "
     "charts — providing directional explanations that satisfy FCA model accountability requirements."),
    ("Layer 5 — Data Layer", RGBColor(0xe6, 0x77, 0x00),
     "PostgreSQL: primary ACID-compliant relational database for all financial records and audit events. "
     "Redis: high-speed cache for risk scores, FX rates, and session tokens. "
     "Apache Kafka: event streaming backbone for durable, replayable event flows. "
     "S3-compatible blob storage: identity documents, FCA audit packs, reconciliation evidence, policy files."),
    ("Layer 6 — Integration Layer", C_RED,
     "Payment scheme adapters ingest batch files (SFTP/file drop) from BACS, Faster Payments, CHAPS, "
     "SEPA, Mastercard, and Visa — each scheme's format is abstracted behind a common internal interface. "
     "Scheme data is batch-processed overnight/early morning to meet the 06:00 UK reconciliation SLA. "
     "Third-party KYC/AML vendor fees (Experian, ComplyAdvantage, Refinitiv) are billed directly to "
     "EMI clients — they are not included in the SEQATO licence fee. "
     "All integrations wrapped in circuit breakers for graceful degradation."),
    ("Layer 7 — Security & Infrastructure Layer", RGBColor(0x49, 0x50, 0x57),
     "Kubernetes: container orchestration across availability zones with self-healing. "
     "HashiCorp Vault: secrets and encryption key management — no credentials in source code. "
     "SIEM: centralised log aggregation and real-time threat detection. "
     "Terraform + Helm: all infrastructure as code, version-controlled and reproducible. "
     "ArgoCD: GitOps continuous deployment with full auditability."),
]

for layer_title, col, layer_desc in layers:
    sub_heading(doc, layer_title, col, size=12)
    body(doc, layer_desc)
    doc.add_paragraph()

page_break(doc)

# ── Feature Module Catalogue ───────────────────────────────────────────────────
sub_heading(doc, "Feature Module Catalogue", C_BLUE, size=15)
body(doc,
    "The platform is organised into three priority groups aligned to TSG's commercial roadmap. "
    "Group 1 (PS25/12 Compliance) must be live by 7th May 2026 — the FCA hard deadline. "
    "Group 2 (EMI Intel) and Group 3 (Onboarding & Sales) follow in priority order, "
    "with the plan structured to allow TSG to reprioritise mid-stream if a client requests a "
    "specific combination (e.g. PS25/12 + Onboarding).")
doc.add_paragraph()

# RBAC Roles
sub_heading(doc, "RBAC Role Framework", C_RED, size=13)
note(doc, "Applied uniformly across all modules — enforced at API Gateway and domain service layers")
make_table(doc,
    ["Role", "Permissions", "Key Restrictions"],
    [
        ["Operator / Analyst",    "View all dashboards, run reports, flag alerts",                      "Cannot freeze accounts or create AML cases"],
        ["Supervisor",            "All Analyst permissions + approve freeze actions on accounts",         "Cannot access Threshold Settings or Audit Log admin"],
        ["Compliance Officer",    "All Supervisor permissions + escalate to AML cases, submit SARs",     "Cannot change system configuration"],
        ["Compliance Manager",    "All Officer permissions + full Audit Log access, manage policies",     "Cannot change infrastructure settings"],
        ["Admin",                 "All Manager permissions + Threshold Settings changes (with approval workflow)", "Changes require second Admin sign-off"],
    ],
    [Inches(1.5), Inches(2.8), Inches(2.2)]
)
doc.add_paragraph()

# GROUP 1
sub_heading(doc, "GROUP 1 — PS25/12 Compliance Features", RGBColor(0x2e, 0x7d, 0x32), size=14)
note(doc, "FCA deadline: 7th May 2026  |  Streams A (Java), B (Java), C (Node.js)")
doc.add_paragraph()

g1_modules = [
    ("SAF-1  Safeguarding Balance Monitor + Breach Predictor", "Stream A — Java/Spring Boot + Python AI",
     "Real-time comparison of safeguarding account balance vs. e-money outstanding, with T+1/T+3/T+5 "
     "aging buckets for unallocated funds. Automatic breach detection with multi-level alert escalation. "
     "Monthly FCA return pre-population and annual audit pack generation (PDF). "
     "ARIMA statistical breach predictor built by Stream A Java team for FCA Day 1; "
     "enhanced to full ML model by Stream D by 6 May. "
     "API contract between streams agreed by 14 Apr (end of Sprint 0). "
     "Blue-Green deployment with 60-second auto-rollback for this module specifically."),
    ("SAF-2  Safeguarding Reconciliation Engine (Extended)", "Stream A — Java/Spring Boot",
     "Extended daily safeguarding reconciliation: internal ledger vs. safeguarding account comparison, "
     "T+1/T+3/T+5 aging buckets for unallocated and unidentified funds, FX balance handling at prior "
     "day closing exchange rate, agent and distributor fund separation (as required by PS25/12). "
     "Automated monthly FCA safeguarding return pre-population. "
     "Acknowledgement letter tracking: letter sent date, bank response received, expiry, renewal reminder "
     "with traffic-light compliance status. Output available by 06:00 UK time daily (SLA)."),
    ("REC-1  Scheme Reconciliation — BACS & Faster Payments", "Stream B — Java/Spring Boot",
     "Batch file ingestion (SFTP) for BACS and Faster Payments. Suspense bucket management with aging. "
     "Exception drill-down with manual override capability. Per-scheme status dashboard (green/amber/red). "
     "Reconciliation output available by 06:00 UK time daily (SLA). "
     "Each payment scheme integration is priced separately from the licence fee. "
     "Reconciliation differences document to be provided by TSG before dev start."),
    ("REC-2  Scheme Reconciliation — CHAPS, SEPA & Card Schemes", "Stream B — Java/Spring Boot",
     "Extends REC-1 to cover CHAPS, SEPA, Mastercard, Visa, and Amex. "
     "Same suspense management and exception workflow. Common reconciliation interface across all schemes. "
     "Integration per scheme charged to EMI client separately."),
    ("GOV-1  Governance Hub", "Stream C — Node.js/TypeScript",
     "NLP engine parses internal policy documents and cross-references them against the FCA Handbook "
     "and PS25/12 text. Flags gaps and inconsistencies. Generates suggested policy language. "
     "Tracks version history with a full approval audit trail (Compliance Manager+ required for sign-off). "
     "Tracks acknowledgement letters: sent date, bank response received, expiry, renewal reminder — "
     "traffic-light compliance status indicator."),
    ("AUD-1  Audit Evidence Generator", "Stream A — Java/Spring Boot",
     "Assembles a court-ready FCA Audit Evidence Pack as a structured PDF. Covers all PS25/12 obligations: "
     "safeguarding records, reconciliation runs, policy version history, breach events, and resolution logs. "
     "Supports annual audit cycle with configurable date range and per-obligation filtering."),
    ("PS25-4  Scenario Lab / Threshold Configuration Panel", "Stream A — Java/Spring Boot",
     "Full configuration UI for EMI compliance staff to set and adjust operational thresholds: "
     "velocity limit (e.g. 15 transactions / 10 minutes), FX tolerance (e.g. $0.05), "
     "circular flow detection hops, dormancy period, unallocated funds aging buckets (T+1/T+3/T+5). "
     "All thresholds configurable per customer segment. Admin approval workflow required for changes. "
     "Audit trail records every threshold change with before/after values."),
]

for mod_title, stream, mod_desc in g1_modules:
    labeled(doc, f"{mod_title}  —  ", stream)
    body(doc, mod_desc)
    doc.add_paragraph()

page_break(doc)

# GROUP 2
sub_heading(doc, "GROUP 2 — EMI Intel Features", RGBColor(0x15, 0x65, 0xc0), size=14)
note(doc, "Post-PS25/12 delivery  |  Streams C (Node.js), D (Python AI)")
doc.add_paragraph()

g2_modules = [
    ("AI-1  Wallet Detective (AML Network Analysis)", "Stream D — Python/AI",
     "Interactive network graph visualisation: nodes represent wallets, edges represent transactions. "
     "Detects three cluster types: Circular Flow (funds returned to origin), Micro-Split (structuring), "
     "High Velocity (suspicious burst patterns). Each cluster receives a confidence score with SHAP "
     "waterfall feature attributions — showing directional contribution of each signal. "
     "Workflow: Inspect → Freeze → Escalate. Freeze requires Supervisor role; Escalate creates an AML "
     "case automatically with a reference number. Complies with MLR 2017 and FCA FG24/1."),
    ("AI-2  Merchant Risk DNA", "Stream D — Python/AI",
     "Merchant risk profile built from external intelligence signals: web presence scraping "
     "(domain age, SSL status, review sentiment), Google Reviews sentiment analysis, Companies House "
     "filing history (late filings, dissolved directors), HMRC VAT status, adverse media search results. "
     "Combined into a 'DNA' risk profile with SHAP breakdown showing each signal's contribution. "
     "Risk band assigned (Low / Medium / High / Critical) driving automated monitoring frequency."),
    ("GOV-2  Regulatory Change Scanner", "Stream C — Node.js/TypeScript",
     "Auto-fetches FCA policy announcements and regulatory updates on a scheduled basis. "
     "Maps each regulatory change to affected internal controls and policy documents. "
     "Shows 'impact areas' and 'suggested control updates'. Sends alerts to Compliance Manager "
     "when a change requires policy action. Tracks completion status per control update."),
    ("REC-3  Intelligence Hub", "Stream B — Java/Spring Boot",
     "Top-level aggregated dashboard combining alerts, AI recommendations, and smart actions from "
     "all platform modules into a single unified feed. Operators can view and act on high-priority "
     "items without drilling into individual modules. Smart Action Feed allows one-click actions "
     "(freeze, escalate, dismiss) on any alert type. Configurable by role."),
    ("GOV-3  Compliance Co-pilot", "Stream C — Node.js/TypeScript",
     "Natural language query interface: 'Show me all transactions over £10,000 in the last 30 days.' "
     "Auto-SAR (Suspicious Activity Report) generation with pre-filled NCA submission fields. "
     "AML case management workflow with status tracking. Evidence bundle assembly for NCA submissions. "
     "Full audit trail of every AI recommendation accepted or rejected by a compliance officer. "
     "Regulatory references: MLR 2017, FCA FG24/1 explicitly cited in generated documents."),
]

for mod_title, stream, mod_desc in g2_modules:
    labeled(doc, f"{mod_title}  —  ", stream)
    body(doc, mod_desc)
    doc.add_paragraph()

page_break(doc)

# GROUP 3
sub_heading(doc, "GROUP 3 — EMI Onboarding & Sales Features", RGBColor(0xe6, 0x51, 0x00), size=14)
note(doc, "Onboarding: Stream E (Python AI + Node.js)  |  Sales: Stream D (Python AI)")
doc.add_paragraph()

g3_modules = [
    ("OB-1  Onboarding Wizard — 8 Steps + AI Extraction", "Stream E — Python AI + Node.js",
     "Guided 8-step onboarding wizard: (1) Company Details, (2) Director Information, "
     "(3) Beneficial Owners / UBOs (all >25% ownership), (4) Business Activity, "
     "(5) Expected Transaction Volumes, (6) Document Upload (passport/driving licence OCR), "
     "(7) Automated Checks (13 checks run in parallel), (8) Review & Submit. "
     "OTP verification for applicant identity confirmation at step 8. "
     "Hosted on the main platform domain (not a separate subdomain) to avoid UX fragmentation."),
    ("OB-2  13 Automated KYC/KYB Checks + Risk Journey", "Stream E — Python AI + Node.js",
     "All 13 automated checks: (1) Companies House verification, (2) Director identity OCR, "
     "(3) PEP screening, (4) Sanctions (OFAC/HMT/UN), (5) Adverse media, (6) HMRC VAT, "
     "(7) Website verification (domain/SSL/live status), (8) Internal blacklist + shared fraud DB, "
     "(9) FCA Register cross-reference, (10) UBO verification, (11) AML risk scoring, "
     "(12) Transaction volume plausibility, (13) Geographic risk assessment. "
     "Third-party vendor fees (Experian, ComplyAdvantage, Refinitiv) billed directly to the EMI client. "
     "Dynamic Risk Journey: high-risk business types trigger additional questions on fund sources, "
     "transaction corridors, and third-party payment arrangements."),
    ("OB-3  Onboarding Case Management", "Stream E — Node.js/TypeScript",
     "Full case management for pending, referred, and declined applications. "
     "Manual review workflow for cases that fail automated checks. "
     "Document re-submission flow. Decision audit trail with timestamps and reviewer identity. "
     "Integration with Governance Hub for policy-consistent decision making."),
    ("AI-3  EMI Sales — Upsell & Cross-Sell Engine", "Stream D — Python AI",
     "Customer portfolio view with Lifetime Value (LTV) metric per EMI client. "
     "Churn probability ML model with monthly score updates. Revenue contribution tracking. "
     "Historical activity trends (logins, transaction volume — 6-month rolling). "
     "AI-generated retention action recommendations with projected revenue uplift "
     "(e.g. '5% retention improvement → £X additional ARR'). "
     "Cross-sell opportunity identification: FX hedging, multi-currency accounts, premium tiers. "
     "Shows conversion probability and projected revenue per opportunity. "
     "Launch Campaign button triggers configurable downstream outreach workflow."),
    ("SAL-1  Sales Intelligence Dashboard", "Stream D — Python AI",
     "Sales team view of pipeline, renewal risk, and upsell opportunities ranked by revenue potential. "
     "SHAP breakdown of churn probability drivers per client. "
     "Configurable alert thresholds for churn risk and upsell trigger events."),
]

for mod_title, stream, mod_desc in g3_modules:
    labeled(doc, f"{mod_title}  —  ", stream)
    body(doc, mod_desc)
    doc.add_paragraph()

# Commercial model note
sub_heading(doc, "Commercial and Pricing Model", C_BLUE, size=13)
make_table(doc,
    ["Revenue Tier", "Modules Included", "Approx. Monthly Value per EMI Client"],
    [
        ["PS25/12 Only",              "Group 1 features only",                    "~£1,500/month"],
        ["Full EMI Intel",            "Group 1 + Group 2 features",               "~£4,000/month"],
        ["Intel + Onboarding",        "Group 1 + Group 2 + Onboarding modules",   "~£8,000/month"],
        ["Full Platform",             "All groups including EMI Sales",            "Platinum tier"],
    ],
    [Inches(1.6), Inches(2.5), Inches(2.4)]
)
note(doc,
    "Integration fees: each payment scheme integration (BACS, FPS, Mastercard, etc.) is priced "
    "separately on top of the licence fee. Third-party KYC/AML vendor fees (Experian, "
    "ComplyAdvantage, Refinitiv) are passed through directly to the EMI client and are not "
    "included in the SEQATO licence fee. Target market: 200+ UK EMIs initially, "
    "then GCC EMIs following regional regulatory alignment.")
doc.add_paragraph()

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 7 — DATA FLOW DIAGRAM
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "7", "Data Flow Diagram", C_BLUE)
divider(doc)
body(doc,
    "The data flow diagram illustrates how data moves through the 360 EMI platform across two primary "
    "lifecycle flows. Both flows share the same five-lane swimlane structure, demonstrating how a single "
    "platform serves both real-time compliance operations and customer lifecycle management.")
note(doc, "Diagram file: diagrams/diagram3-data-flow.excalidraw  |  Open at https://excalidraw.com")
doc.add_paragraph()

sub_heading(doc, "Swimlane Structure", C_BLUE)
make_table(doc,
    ["Lane", "Actor", "Role"],
    [
        ["1", "Merchant / Customer",    "Initiates actions; receives decisions"],
        ["2", "External Providers",     "Payment schemes, KYC providers, FX feeds"],
        ["3", "360 EMI Platform",       "Core processing — AI engines, compliance logic"],
        ["4", "Data Layer",             "Persistence — PostgreSQL, Kafka, blob storage"],
        ["5", "Compliance Team & FCA",  "Receives outputs — reports, alerts, audit packs"],
    ],
    [Inches(0.5), Inches(2.0), Inches(4.0)]
)

sub_heading(doc, "Flow 1 — Transaction Lifecycle", C_BLUE)
flow1_steps = [
    ("Step 1 — Payment Transaction Received",
     "A transaction arrives from an external payment scheme (Visa, Mastercard, Faster Payments, or SEPA) "
     "in the scheme's native format. Each scheme has a different structure, file format, and settlement timing."),
    ("Step 2 — Scheme Adapter",
     "The Integration Layer's Scheme Adapter normalises the raw transaction data into the platform's internal "
     "format, validates it, and routes it to the appropriate processing pipeline. Unidentified transactions "
     "are flagged and routed to the Unallocated Funds Handler."),
    ("Step 3 — Event Published to Kafka",
     "A normalised transaction event is published to the Kafka event stream. This decouples ingestion from "
     "processing — the transaction is durably recorded before any downstream processing begins. No transaction "
     "is lost even if a downstream service is temporarily unavailable."),
    ("Step 4 — Reconciliation AI Engine",
     "The engine consumes the Kafka event and performs the two mandatory PS25/12 reconciliation steps: "
     "(1) Internal reconciliation — compares all customer balances against the safeguarding requirement; "
     "(2) External reconciliation — matches the internal safeguarding resource against the bank/custodian "
     "confirmed balance via open banking APIs. Any shortfall triggers an immediate same-day top-up workflow; "
     "any excess triggers a same-day removal alert. FX-denominated balances are converted using the prior "
     "business day's closing spot rate before inclusion in the requirement calculation. Unmatched or "
     "unidentified funds are classified as 'unidentified relevant funds' and included in the safeguarding "
     "requirement until resolved. Agent/distributor-held funds are reconciled as a separate tracked category. "
     "The daily reconciliation report is produced by 06:00 UK time."),
    ("Step 5 — Safeguarding Breach Predictor",
     "After reconciliation, the AI predictor analyses the updated safeguarding balance against the predicted "
     "end-of-day position — factoring in pending settlements, FX movements (using prior day spot rates), "
     "agent/distributor fund flows, and historical patterns. Breach alerts are raised immediately to the "
     "compliance team if thresholds are at risk, with a specific recommended action and top-up amount."),
    ("Step 6 — FCA Report Generated & Filed",
     "The PS25/12 Compliance Engine compiles the daily output into the required FCA format. The Monthly FCA "
     "Safeguarding Return is generated on schedule for compliance team review before submission. All outputs "
     "are stored as immutable audit evidence."),
]
for step_title, step_desc in flow1_steps:
    labeled(doc, f"{step_title}  —  ", step_desc)
doc.add_paragraph()

sub_heading(doc, "Flow 2 — Merchant Onboarding Lifecycle", C_BLUE)
flow2_steps = [
    ("Step 1 — Merchant Applies",
     "A new merchant submits their onboarding application through the self-service portal, uploading identity "
     "documents and business registration details. The application triggers the automated onboarding pipeline."),
    ("Step 2 — KYC / AML Provider",
     "The platform routes the merchant's identity data to a third-party KYC and AML screening provider for "
     "sanctions checks, PEP screening, and document verification. Results are returned asynchronously."),
    ("Step 3 — KYC/KYB Engine — AI Processing",
     "The AI engine extracts and cross-validates data from documents, runs completeness checks, and flags "
     "discrepancies for human review. A preliminary risk indicator is generated."),
    ("Step 4 — Merchant Risk Analyser",
     "Applies a deterministic regulatory scoring framework combined with AI-derived signals to produce a "
     "final risk score and assign a risk band (Low / Medium / High). The risk band determines the monitoring "
     "frequency applied to the merchant's account going forward."),
    ("Step 5 — Risk Score Stored in PostgreSQL",
     "The risk score, risk band, monitoring frequency, and full decision audit trail are persisted to the "
     "database. This record is immutable — future changes create a new audit entry rather than overwriting."),
    ("Step 6 — Onboarding Approved / Referred",
     "Based on the risk score, the platform automatically approves low-risk merchants, refers medium-risk "
     "merchants for manual review, or rejects high-risk applications. The merchant receives an automated "
     "notification with the outcome."),
    ("Step 7 — Governance Hub Recorded",
     "The full onboarding decision — including all supporting evidence, KYC results, risk score, and "
     "approval rationale — is recorded in the Safeguarding Governance Hub. This creates the compliance "
     "record required for FCA audit and triggers the acknowledgement letter workflow."),
]
for step_title, step_desc in flow2_steps:
    labeled(doc, f"{step_title}  —  ", step_desc)
doc.add_paragraph()

sub_heading(doc, "Key Design Decisions Reflected in the Flows", C_BLUE)
make_table(doc,
    ["Decision", "Rationale"],
    [
        ["Kafka as event backbone",         "Decouples ingestion from processing; guarantees no data loss during service restarts"],
        ["Async third-party calls",         "KYC provider calls are non-blocking — platform continues processing while waiting"],
        ["Immutable audit records",         "Every decision creates a new record, never overwrites — meets FCA audit requirements"],
        ["Risk score → monitoring freq.",   "Automated risk-based monitoring removes manual compliance workload"],
        ["All outputs to Governance Hub",   "Single source of truth for all compliance evidence — one place for FCA to audit"],
    ],
    [Inches(2.2), Inches(4.3)]
)

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 8 — END-TO-END ARCHITECTURE DIAGRAM
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "8", "End-to-End Architecture Diagram", C_BLUE)
divider(doc)
body(doc,
    "The end-to-end architecture diagram presents a mid-level view of the complete 360 EMI platform, "
    "organised as seven horizontal layers. Each layer contains the named services, engines, and "
    "infrastructure components responsible for that concern.")
note(doc, "Diagram files: diagrams/diagram4-architecture.png  |  diagrams/diagram4-architecture.excalidraw")
doc.add_paragraph()

# Embed PNG if available
try:
    doc.add_picture(
        r"C:\Sudeep\SEQATO Projects\TSG 360 EMI\docs\diagrams\diagram4-architecture.png",
        width=Inches(6.3)
    )
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap = doc.add_paragraph("Figure 1 — TSG 360 EMI End-to-End Architecture")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.runs[0].font.size = Pt(9)
    cap.runs[0].italic = True
    cap.runs[0].font.color.rgb = C_GREY
    doc.add_paragraph()
    print("Architecture PNG embedded.")
except Exception as e:
    note(doc, "[Architecture diagram — see diagrams/diagram4-architecture.png]")
    print(f"PNG embed skipped: {e}")

sub_heading(doc, "Architecture Layers — Component Detail", C_BLUE)

arch_layers = [
    ("① Presentation Layer", C_BLUE, [
        ("React / TypeScript Web App",    "Single-page application; role-based rendering for all user types"),
        ("Compliance Dashboard",          "Real-time view of safeguarding positions, reconciliation status, and breach alerts"),
        ("Admin Portal",                  "Platform administration — tenant management, user roles, system config"),
        ("Audit Trail Viewer",            "Immutable log viewer for FCA audit evidence; filterable by date, user, event type"),
    ]),
    ("② API Gateway Layer", C_ORANGE, [
        ("Kong Gateway",                    "Central API routing, load balancing, request transformation"),
        ("WAF",                             "Web Application Firewall — blocks malicious traffic before it reaches services"),
        ("Rate Limiter & DDoS Protection",  "Prevents API abuse; protects platform availability"),
        ("OAuth 2.0 / JWT Auth",            "Validates all authentication tokens before routing requests"),
        ("API Versioning",                  "Ensures backward compatibility as modules are updated"),
    ]),
    ("③ Application Services Layer", C_GREEN, [
        ("Onboarding Service",     "Orchestrates the merchant/customer onboarding workflow end-to-end"),
        ("Reconciliation Service", "Coordinates daily reconciliation runs across all payment schemes"),
        ("Risk Scoring Service",   "Routes and aggregates risk assessment requests to domain engines"),
        ("Reporting Service",      "Generates FCA returns, audit packs, and on-demand compliance reports"),
        ("Governance Service",     "Manages policies, acknowledgement letters, and 3rd party due diligence"),
        ("Analytics Service",      "Surfaces upsell, churn, and channel analytics to the presentation layer"),
    ]),
    ("④ Domain / AI Services Layer", C_PURPLE, [
        ("PS25/12 Compliance Engine",       "Enforces all 12 FCA PS25/12 compliance workflows; central orchestrator"),
        ("Safeguarding Predictor (AI)",     "Forecasts safeguarding shortfalls using transaction flows, FX rates, and settlement cycles"),
        ("KYC/KYB Engine (AI)",             "Extracts and validates identity data from documents; drives onboarding decisions"),
        ("AML Detection Engine",            "Analyses transaction network patterns to detect money laundering signals"),
        ("Merchant Risk Analyser (AI)",     "Scores merchants using deterministic rules + AI-derived signals; assigns risk bands"),
        ("Upsell & Churn Analytics (AI)",   "Identifies revenue opportunities and churn risk from transaction behaviour"),
    ]),
    ("⑤ Data Layer", RGBColor(0xe6, 0x77, 0x00), [
        ("PostgreSQL (Transactional DB)",  "ACID-compliant relational database for all financial records and audit events"),
        ("Redis (Cache)",                  "High-speed cache for risk scores, FX rates, and session data"),
        ("Apache Kafka (Event Stream)",    "Durable event backbone for all inter-service async communication"),
        ("S3 / Blob (Documents & Audit)", "Stores uploaded documents, FCA audit packs, and reconciliation evidence"),
    ]),
    ("⑥ Integration Layer", C_RED, [
        ("Visa / MC Adapter",         "Ingests and normalises Visa and Mastercard scheme transaction files"),
        ("Faster Payments Adapter",   "Handles UK Faster Payments transaction data and settlement notifications"),
        ("SEPA Adapter",              "Processes SEPA payment scheme data for cross-border EMIs"),
        ("FCA Reporting API",         "Submits monthly FCA Safeguarding Returns in the required regulatory format"),
        ("KYC / AML Provider",        "Third-party identity verification and sanctions screening integration"),
        ("FX Rate Feed",              "Real-time and historical exchange rate data for safeguarding calculations"),
    ]),
    ("⑦ Security & Infrastructure Layer", RGBColor(0x49, 0x50, 0x57), [
        ("Kubernetes",          "Container orchestration — scaling, health checking, and self-healing of all services"),
        ("HashiCorp Vault",     "Centralised secrets management — API keys, DB credentials, encryption keys"),
        ("SIEM (Monitoring)",   "Aggregates logs across all layers; real-time threat detection and alerting"),
        ("Terraform (IaC)",     "All infrastructure defined as versioned, auditable code"),
        ("ArgoCD (GitOps)",     "Declarative, Git-driven deployment of all Kubernetes workloads"),
    ]),
]

for layer_name, layer_color, comps in arch_layers:
    sub_heading(doc, layer_name, layer_color, size=12)
    make_table(doc,
        ["Component", "Purpose"],
        [[c, p] for c, p in comps],
        [Inches(2.2), Inches(4.3)]
    )

sub_heading(doc, "Key Architectural Properties", C_BLUE)
make_table(doc,
    ["Property", "How It Is Achieved"],
    [
        ["No single point of failure",  "All stateless services run with minimum 2 replicas; auto-failover via Kubernetes"],
        ["Zero secrets in code",        "All credentials managed by HashiCorp Vault; injected at runtime"],
        ["Full audit trail",            "Kafka event log + PostgreSQL audit records cover every state change"],
        ["Scheme-agnostic",             "Each payment scheme has its own adapter — adding a new scheme requires no platform changes"],
        ["AI-isolated",                 "All AI models run in dedicated containers — swappable without affecting other layers"],
        ["FCA-ready by design",         "PS25/12 Engine is a first-class component at the core of the domain layer, not a bolt-on"],
    ],
    [Inches(2.0), Inches(4.5)]
)

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 9 — TECH STACK DETAILS
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "9", "Tech Stack Details", C_DARK)
divider(doc)
body(doc,
    "The technology stack is selected by layer, with each choice driven by three criteria: "
    "fit for purpose, financial-grade reliability (proven in regulated environments), and "
    "open source safety (vetted for licence compatibility, security track record, and active maintenance). "
    "All 47 components carry a vetting status.")
doc.add_paragraph()

# Vetted key
sub_heading(doc, "Vetted Column Key", C_DARK, size=11)
make_table(doc,
    ["Symbol", "Meaning"],
    [
        ["✅",    "Vetted — actively maintained, permissive licence (MIT/Apache 2.0/BSD), widely adopted in financial services"],
        ["✅⚠",  "Vetted with note — acceptable for use, minor licence or version consideration noted"],
        ["⚠️",   "Review required — licence change or dependency note; commercial alternative recommended"],
    ],
    [Inches(0.7), Inches(5.8)]
)

# Language strategy note
body(doc,
    "Language strategy: Java 17/Spring Boot 3 — compliance-critical financial services (PS25/12, Reconciliation, "
    "Safeguarding, Reporting). Python 3.11 — all AI/ML services (Safeguarding Predictor, KYC/KYB, AML Detection, "
    "Merchant Risk, Upsell Analytics). Node.js 20/TypeScript — lighter orchestration services (Governance, Analytics API). "
    "React 18/TypeScript — frontend, all user-facing dashboards.")
doc.add_paragraph()

tech_layers = [
    ("Layer 1 — Presentation Layer  (TypeScript / React 18)", C_BLUE, [
        ("React",           "18.x", "Core UI framework — component-based, role-based rendering",                "MIT",                  "✅"),
        ("TypeScript",      "5.x",  "Type-safe JavaScript — reduces runtime errors in financial UI",           "Apache 2.0",           "✅"),
        ("Vite",            "5.x",  "Build tool — fast bundling and hot reload",                               "MIT",                  "✅"),
        ("TanStack Query",  "5.x",  "Server state management — caching, background refresh of dashboard data", "MIT",                  "✅"),
        ("React Router",    "6.x",  "Client-side routing — role-based route protection",                       "MIT",                  "✅"),
        ("Tailwind CSS",    "3.x",  "Utility-first CSS — consistent, accessible UI styling",                   "MIT",                  "✅"),
        ("Axios",           "1.x",  "HTTP client — standardised API calls with auth token injection",          "MIT",                  "✅"),
        ("Recharts",        "2.x",  "Chart library — compliance dashboards, safeguarding position graphs",     "MIT",                  "✅"),
    ]),
    ("Layer 2 — API Gateway Layer", C_ORANGE, [
        ("Kong Gateway",        "3.x",    "API gateway — routing, rate limiting, load balancing",              "Apache 2.0",  "✅"),
        ("Keycloak",            "24.x",   "OAuth 2.0 / OpenID Connect — SSO, MFA, RBAC token issuance",       "Apache 2.0",  "✅"),
        ("cert-manager",        "Latest", "Automated TLS certificate provisioning and renewal",                "Apache 2.0",  "✅"),
        ("NGINX Ingress",       "1.x",    "Kubernetes ingress — routes external traffic into the cluster",     "Apache 2.0",  "✅"),
        ("ModSecurity (WAF)",   "3.x",    "Open source WAF rules — OWASP Core Rule Set for Kong",             "Apache 2.0",  "✅"),
    ]),
    ("Layer 3 — Application Services Layer  (Java 17 + Node.js 20)", C_GREEN, [
        ("Java",          "17 LTS", "Runtime for compliance-critical services",                                        "GPL w/ CE",   "✅"),
        ("Spring Boot",   "3.x",   "Application framework — DI, REST APIs, transaction management",                   "Apache 2.0",  "✅"),
        ("Spring Security","6.x",  "Authentication and authorisation within Java services",                            "Apache 2.0",  "✅"),
        ("Spring Data JPA","3.x",  "Database access layer — ORM, repository pattern, ACID transactions",              "Apache 2.0",  "✅"),
        ("Hibernate",     "6.x",   "JPA implementation — SQL generation, lazy loading",                                "LGPL 2.1",    "✅⚠ LGPL acceptable as library dependency"),
        ("Flyway",        "9.x",   "Database migration management — versioned schema changes",                         "Apache 2.0",  "✅"),
        ("MapStruct",     "1.x",   "Compile-time DTO mapping — no reflection overhead",                                "Apache 2.0",  "✅"),
        ("Resilience4j",  "2.x",   "Circuit breaker, retry, rate limiter — wraps all external calls",                  "Apache 2.0",  "✅"),
        ("Node.js",       "20 LTS","Runtime for Governance and Analytics services",                                    "MIT",         "✅"),
        ("Fastify",       "4.x",   "High-performance Node.js HTTP framework for lightweight services",                 "MIT",         "✅"),
        ("Zod",           "3.x",   "TypeScript-first schema validation — validates all API inputs",                    "MIT",         "✅"),
    ]),
    ("Layer 4 — Domain / AI Services Layer  (Java 17 + Python 3.11)", C_PURPLE, [
        ("Python",              "3.11+",   "Runtime for all AI/ML services",                                    "PSF",         "✅"),
        ("FastAPI",             "0.110+",  "High-performance Python REST framework — async, auto OpenAPI",      "MIT",         "✅"),
        ("Pydantic",            "2.x",     "Data validation for all AI service inputs and outputs",             "MIT",         "✅"),
        ("scikit-learn",        "1.4+",    "ML algorithms — merchant risk scoring, churn prediction",           "BSD 3-Clause","✅"),
        ("pandas",              "2.x",     "Data processing for reconciliation and analytics",                  "BSD 3-Clause","✅"),
        ("NumPy",               "1.26+",   "Numerical computing — financial calculations, FX transformations",  "BSD 3-Clause","✅"),
        ("PyTorch",             "2.x",     "Deep learning — AML network detection, KYC document AI models",    "BSD 3-Clause","✅"),
        ("HuggingFace Transformers","4.x", "Pre-trained NLP — document extraction for KYC/KYB",                "Apache 2.0",  "✅⚠ Vet specific model licences individually"),
        ("MLflow",              "2.x",     "ML model lifecycle — experiment tracking, model versioning",        "Apache 2.0",  "✅"),
        ("Celery",              "5.x",     "Distributed task queue — async ML inference jobs",                  "BSD 3-Clause","✅"),
    ]),
    ("Layer 5 — Data Layer", RGBColor(0xe6, 0x77, 0x00), [
        ("PostgreSQL",      "16.x",   "Primary transactional database — ACID-compliant, financial-grade",       "PostgreSQL",  "✅"),
        ("PgBouncer",       "1.22+",  "Connection pooler — prevents connection exhaustion under load",          "ISC",         "✅"),
        ("Redis",           "7.x",    "In-memory cache — risk scores, FX rates, session tokens",                "BSD 3-Clause","✅"),
        ("Apache Kafka",    "3.6+",   "Distributed event streaming — durable, replayable event backbone",       "Apache 2.0",  "✅"),
        ("Schema Registry", "7.x",    "Kafka message schema enforcement — prevents breaking event contracts",   "Apache 2.0",  "✅"),
        ("MinIO",           "Latest", "S3-compatible object storage — documents, audit evidence",               "AGPL 3.0",    "✅⚠ Internal use compliant; AWS S3/Azure Blob as cloud alternative"),
        ("Liquibase",       "4.x",    "DB migration tool for audit schema management",                         "Apache 2.0",  "✅"),
    ]),
    ("Layer 6 — Integration Layer", C_RED, [
        ("Apache Camel",  "4.x",  "Enterprise integration — scheme adapters, message routing, transformation",  "Apache 2.0",  "✅"),
        ("OpenAPI",       "3.x",  "API contract definition for all internal and external service interfaces",    "Apache 2.0",  "✅"),
        ("WireMock",      "3.x",  "API mocking — simulates payment scheme and FCA API responses in tests",      "Apache 2.0",  "✅"),
        ("Jackson",       "2.x",  "JSON serialisation/deserialisation — financial data mapping",                 "Apache 2.0",  "✅"),
        ("OkHttp",        "4.x",  "HTTP client for external API calls — KYC providers, FX feeds",               "Apache 2.0",  "✅"),
    ]),
    ("Layer 7 — Security & Infrastructure Layer", RGBColor(0x49, 0x50, 0x57), [
        ("Kubernetes",      "1.29+", "Container orchestration — deployment, scaling, self-healing",              "Apache 2.0",  "✅"),
        ("Helm",            "3.x",   "Kubernetes package manager — standardised release packaging",              "Apache 2.0",  "✅"),
        ("ArgoCD",          "2.x",   "GitOps continuous deployment — declarative, auditable deployments",        "Apache 2.0",  "✅"),
        ("Terraform",       "1.7+",  "Infrastructure as Code — all cloud/on-premise infra defined as code",     "BSL 1.1",     "✅⚠ BSL; internal infrastructure use fully permitted"),
        ("HashiCorp Vault", "1.15+", "Secrets management — API keys, DB credentials, encryption key management","BSL 1.1",     "✅⚠ BSL; internal use fully permitted"),
        ("Prometheus",      "2.x",   "Metrics collection — service health, latency, error rates",               "Apache 2.0",  "✅"),
        ("Grafana",         "10.x",  "Metrics dashboards — operational observability",                          "AGPL 3.0",    "✅⚠ AGPL; internal monitoring tool, not distributed"),
        ("OpenSearch",      "2.x",   "Log aggregation and search — SIEM foundation",                            "Apache 2.0",  "✅"),
        ("Trivy",           "0.50+", "Container and dependency vulnerability scanning in CI/CD",                 "Apache 2.0",  "✅"),
        ("SonarQube Community","10.x","Static code analysis — quality gates on every pull request",              "LGPL/Prop.",  "✅⚠ Community edition sufficient; Enterprise recommended"),
        ("GitHub Actions",  "N/A",   "CI/CD orchestration — build, test, deploy pipeline automation",           "Proprietary", "✅"),
        ("Docker",          "25.x",  "Container runtime — consistent packaging across all environments",         "Apache 2.0",  "✅"),
    ]),
]

for layer_name, layer_color, rows in tech_layers:
    sub_heading(doc, layer_name, layer_color, size=12)
    make_table(doc,
        ["Technology", "Version", "Purpose", "Licence", "Vetted"],
        rows,
        [Inches(1.5), Inches(0.65), Inches(2.85), Inches(1.0), Inches(0.5)]
    )

page_break(doc)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 10 — DEVELOPMENT TIMELINE
# ══════════════════════════════════════════════════════════════════════════════
section_heading(doc, "10", "Development Timeline", C_GREEN)
divider(doc)
body(doc,
    "The delivery plan is structured into three priority groups, aligned to TSG's commercial roadmap. "
    "Group 1 (PS25/12 Compliance) must reach production by 7th May 2026 — the FCA hard deadline. "
    "Group 2 (EMI Intel) and Group 3 (Onboarding & Sales) follow in priority order, "
    "completing by end of July 2026. All 21 stories follow a consistent lifecycle gate: "
    "BA Story → TSG Sign-off → Dev → Integration Test → TSG UAT → Demo Env Test → TSG Demo Sign-off → NFT → VAPT.")
doc.add_paragraph()

make_table(doc,
    ["", ""],
    [
        ["Sprint 0 (Foundation)",    "07–14 Apr 2026  — shared infrastructure, API contracts, all environments"],
        ["PS25/12 go-live deadline", "7th May 2026  (hard FCA regulatory deadline — non-negotiable)"],
        ["Full platform completion", "End of July 2026  (Groups 1, 2 and 3 all delivered)"],
        ["Weekly delivery cadence",  "Every Friday — feature demo + delivery report shared with TSG"],
        ["TSG sign-off gate",        "Each story requires TSG BA Story Sign-off before development begins"],
        ["Demo environment gate",    "Each story promoted to demo env after UAT; TSG performs final demo test"],
    ],
    [Inches(2.2), Inches(4.3)]
)
doc.add_paragraph()

sub_heading(doc, "Team Composition — 12 People across 5 Streams", C_GREEN)
make_table(doc,
    ["Stream", "Team", "Responsible For"],
    [
        ["Stream A", "Dev Lead + 2 Java Devs",        "Safeguarding, Audit Generator, Scenario Lab, FCA Reporting"],
        ["Stream B", "1 Java Dev",                    "Scheme Reconciliation (all schemes), Intelligence Hub"],
        ["Stream C", "Node.js Dev",                   "Governance Hub, Regulatory Scanner, Compliance Co-pilot"],
        ["Stream D", "2 Python/AI Engineers",         "Wallet Detective, Merchant Risk, Sales AI, Upsell Engine"],
        ["Stream E", "1 Python/AI Dev + React Dev",   "EMI Onboarding (wizard + 13 checks + case management)"],
        ["Shared",   "DevOps + QA Lead + QA Eng + SM","Infrastructure, CI/CD, testing, ceremonies — all streams"],
    ],
    [Inches(0.9), Inches(2.0), Inches(3.6)]
)
doc.add_paragraph()

# Sprint 0
sub_heading(doc, "Sprint 0 — Foundation  (07–14 Apr 2026)", RGBColor(0x75, 0x75, 0x75), size=14)
note(doc, "All streams  |  4 shared infrastructure components delivered in parallel")
make_table(doc,
    ["Story", "Description", "Owner", "Delivery"],
    [
        ["S0-1", "RBAC / Authentication Framework — Keycloak, role hierarchy, permission matrix", "DevOps + Dev Lead", "14 Apr"],
        ["S0-2", "SHAP Attribution Library & Schema — shared AI explainability layer for all modules", "Python Dev 1",     "14 Apr"],
        ["S0-3", "Batch File Ingestion Framework — SFTP adapters for all payment scheme file formats",  "Java Dev 1",       "14 Apr"],
        ["S0-4", "API contracts and OpenAPI specs signed off for all streams",                          "Dev Lead",         "14 Apr"],
    ],
    [Inches(0.6), Inches(3.3), Inches(1.4), Inches(0.8)]
)
doc.add_paragraph()

# Group 1
sub_heading(doc, "GROUP 1 — PS25/12 Compliance  (Demo dates: Apr – Jul 2026)", RGBColor(0x2e, 0x7d, 0x32), size=14)
note(doc, "FCA hard deadline: 7th May 2026 for SAF-1, REC-1, GOV-1. Remaining Group 1 features follow in priority order.")
make_table(doc,
    ["Story ID", "Feature", "Stream", "Dev Start", "TSG BA Sign-off", "Dev Complete", "Int. Test", "TSG UAT", "Demo Env", "TSG Demo Sign-off"],
    [
        ["REC-1",  "Scheme Reconciliation — BACS & Faster Payments",          "B", "10 Apr", "10 Apr", "~22 Apr", "~24 Apr", "~28 Apr", "~01 May", "29 Apr"],
        ["SAF-1",  "Safeguarding Balance Monitor + ARIMA Breach Predictor",    "A", "10 Apr", "10 Apr", "~22 Apr", "~24 Apr", "~28 Apr", "~01 May", "30 Apr"],
        ["GOV-1",  "Governance Hub (NLP policy validation + ack. letters)",    "C", "10 Apr", "10 Apr", "~23 Apr", "~25 Apr", "~29 Apr", "~02 May", "04 May"],
        ["REC-2",  "Scheme Reconciliation — CHAPS, SEPA & Card Schemes",       "B", "05 May", "05 May", "~16 May", "~19 May", "~22 May", "~24 May", "26 May"],
        ["SAF-2",  "Safeguarding Scenario Lab / Forecast Simulator",           "A", "06 May", "06 May", "~17 May", "~20 May", "~23 May", "~25 May", "27 May"],
        ["AUD-1",  "Audit Evidence Generator (complete PS25/12 audit pack)",   "A", "09 Jun", "09 Jun", "~19 Jun", "~22 Jun", "~25 Jun", "~27 Jun", "30 Jun"],
        ["PS25-4", "Threshold Configuration Panel + Scenario Lab",             "A", "06 Jul", "06 Jul", "~14 Jul", "~16 Jul", "~19 Jul", "~21 Jul", "23 Jul"],
    ],
    [Inches(0.65), Inches(2.6), Inches(0.5), Inches(0.65), Inches(0.75), Inches(0.75), Inches(0.65), Inches(0.65), Inches(0.65), Inches(0.85)]
)
note(doc, "TSG BA Story Sign-off is a formal gate before development begins on each story. "
          "TSG Demo Sign-off is the formal confirmation after Demo Environment testing — this date is the TSG-facing delivery date.")
doc.add_paragraph()

# Group 2
page_break(doc)
sub_heading(doc, "GROUP 2 — EMI Intel Features  (Demo dates: May – Jun 2026)", RGBColor(0x15, 0x65, 0xc0), size=14)
note(doc, "Streams C (Node.js) and D (Python AI) — run in parallel after Sprint 0")
make_table(doc,
    ["Story ID", "Feature", "Stream", "Dev Start", "TSG BA Sign-off", "Dev Complete", "Int. Test", "TSG UAT", "Demo Env", "TSG Demo Sign-off"],
    [
        ["AI-1",  "Wallet Detective — AML Graph Analysis + SHAP Workflow",    "D", "10 Apr", "10 Apr", "~22 Apr", "~24 Apr", "~28 Apr", "~02 May", "06 May"],
        ["GOV-2", "Regulatory Change Scanner",                                 "C", "08 May", "08 May", "~18 May", "~20 May", "~23 May", "~24 May", "26 May"],
        ["AI-2",  "Merchant Risk DNA (web intel + SHAP profile)",              "D", "12 May", "12 May", "~22 May", "~25 May", "~28 May", "~30 May", "02 Jun"],
        ["REC-3", "Intelligence Hub — Smart Action Feed",                      "B", "01 Jun", "01 Jun", "~10 Jun", "~12 Jun", "~15 Jun", "~17 Jun", "19 Jun"],
        ["GOV-3", "Compliance Co-pilot — SAR generation + AML case workflow",  "C", "01 Jun", "01 Jun", "~12 Jun", "~15 Jun", "~18 Jun", "~21 Jun", "23 Jun"],
    ],
    [Inches(0.65), Inches(2.6), Inches(0.5), Inches(0.65), Inches(0.75), Inches(0.75), Inches(0.65), Inches(0.65), Inches(0.65), Inches(0.85)]
)
doc.add_paragraph()

# Group 3
sub_heading(doc, "GROUP 3 — EMI Onboarding & Sales  (Demo dates: May – Jul 2026)", RGBColor(0xe6, 0x51, 0x00), size=14)
note(doc, "Streams D (Python AI) and E (Python AI + Node.js) — run in parallel after Sprint 0")
make_table(doc,
    ["Story ID", "Feature", "Stream", "Dev Start", "TSG BA Sign-off", "Dev Complete", "Int. Test", "TSG UAT", "Demo Env", "TSG Demo Sign-off"],
    [
        ["OB-1",  "Onboarding Wizard — 8 Steps + OTP + AI Document Extraction", "E", "10 Apr", "10 Apr", "~23 Apr", "~25 Apr", "~29 Apr", "~02 May", "04 May"],
        ["OB-2",  "13 Automated KYC/KYB Checks + Dynamic Risk Journey",          "E", "22 May", "22 May", "~02 Jun", "~05 Jun", "~08 Jun", "~12 Jun", "15 Jun"],
        ["AI-3",  "EMI Sales — Churn ML Model + Upsell Engine",                  "D", "08 Jun", "08 Jun", "~19 Jun", "~22 Jun", "~25 Jun", "~27 Jun", "29 Jun"],
        ["OB-3",  "Onboarding Case Management + Manual Review Workflow",          "E", "19 Jun", "19 Jun", "~30 Jun", "~02 Jul", "~06 Jul", "~01 Jul", "03 Jul"],
        ["SAL-1", "Sales Intelligence Dashboard + SHAP Churn Drivers",            "D", "09 Jul", "09 Jul", "~20 Jul", "~22 Jul", "~25 Jul", "~27 Jul", "29 Jul"],
    ],
    [Inches(0.65), Inches(2.6), Inches(0.5), Inches(0.65), Inches(0.75), Inches(0.75), Inches(0.65), Inches(0.65), Inches(0.65), Inches(0.85)]
)
doc.add_paragraph()

# Weekly delivery summary
sub_heading(doc, "Weekly Delivery Schedule Summary", C_GREEN)
make_table(doc,
    ["Period", "Dates", "Delivery"],
    [
        ["Sprint 0",      "07–14 Apr",      "RBAC framework, SHAP library, batch file ingestion, API contracts"],
        ["Week 2–3",      "10–25 Apr",      "REC-1, SAF-1, GOV-1, AI-1, OB-1 all in development simultaneously"],
        ["End April",     "29–30 Apr",      "REC-1 TSG Demo Sign-off (29 Apr); SAF-1 TSG Demo Sign-off (30 Apr)"],
        ["Early May",     "04–07 May",      "GOV-1 + OB-1 demo (04 May); AI-1 demo (06 May); PS25/12 GO-LIVE (07 May)"],
        ["Mid–Late May",  "26–27 May",      "REC-2 (26 May); GOV-2 (26 May); SAF-2 (27 May) — Group 1+2 wave 2"],
        ["Early Jun",     "02 Jun",         "AI-2 Merchant Risk DNA demo"],
        ["Mid Jun",       "15–23 Jun",      "OB-2 (15 Jun); REC-3 Intelligence Hub (19 Jun); GOV-3 Co-pilot (23 Jun)"],
        ["Late Jun",      "29–30 Jun",      "AI-3 Sales Engine (29 Jun); AUD-1 Audit Pack (30 Jun)"],
        ["Early Jul",     "03–04 Jul",      "OB-3 Onboarding Case Management (03 Jul)"],
        ["Late Jul",      "23–29 Jul",      "PS25-4 Threshold Config (23 Jul); SAL-1 Sales Dashboard (29 Jul) — PLATFORM COMPLETE"],
    ],
    [Inches(1.0), Inches(1.2), Inches(4.3)]
)
note(doc, "Weekly Friday delivery reports include: features delivered, TSG sign-offs obtained, "
          "test results, defects raised/resolved, NFT and VAPT status, next week plan, risks and blockers.")
doc.add_paragraph()

# Key Assumptions
sub_heading(doc, "Key Assumptions", C_GREEN)
assumptions = [
    "TSG BA Story Sign-off provided within 3 business days of story being submitted — required before dev begins",
    "TSG provides test data for UAT by 25th April — required for PS25/12 UAT to start on schedule",
    "Payment scheme credentials (Visa/MC/FPS/SEPA) available by 7th April — needed for REC-1 integration",
    "Reconciliation differences document provided by TSG before REC-1 dev start (10 Apr)",
    "TSG compliance team available for UAT from 28th April — UAT is TSG-owned",
    "No scope changes to Group 1 features during Sprint 0 or development — any change risks the 7 May deadline",
    "Third-party KYC/AML vendor contracts (Experian, ComplyAdvantage, Refinitiv) signed by EMI clients before OB-2 UAT",
    "Open source licence review completed in Sprint 0 — no late licence blockers",
]
for i, a in enumerate(assumptions, 1):
    p_a = doc.add_paragraph()
    p_a.paragraph_format.space_before = Pt(2)
    p_a.paragraph_format.space_after  = Pt(2)
    ra = p_a.add_run(f"{i}.  {a}")
    ra.font.size = Pt(10.5)
doc.add_paragraph()

# Risk Register
sub_heading(doc, "Risk Register", C_GREEN)
make_table(doc,
    ["Risk", "Probability", "Impact", "Mitigation"],
    [
        ["PS25/12 scope creep delays 7 May go-live",  "Medium", "Critical", "Change freeze on Group 1 scope from 14 Apr; any change needs TSG CEO + SEQATO sign-off"],
        ["TSG BA sign-off delayed",                   "Medium", "High",     "BA stories submitted 5 days before dev start; sign-off SLA of 3 business days agreed upfront"],
        ["Payment scheme integration delays",         "Medium", "High",     "WireMock stubs for all schemes in Sprint 0; real integration begins Week 2"],
        ["UAT defects beyond 5 May",                  "Low",    "Critical", "Daily defect triage; Critical fixes deployed to UAT within 24hrs"],
        ["SAF-1 breach predictor ML dependency",      "Medium", "Medium",   "Stream A delivers ARIMA model (FCA Day 1); Stream D ML enhancement follows by 6 May"],
        ["Third-party vendor onboarding delays",      "Low",    "Medium",   "Stub KYC API available for OB-2 dev; real vendor connects before UAT"],
        ["Team member unavailability",                "Low",    "Medium",   "Cross-training across streams; Dev Lead is backup for any stream"],
        ["VAPT findings block go-live",               "Low",    "High",     "VAPT scheduled per group, not at end — findings resolved incrementally"],
    ],
    [Inches(2.2), Inches(0.9), Inches(0.7), Inches(2.7)]
)

# ══════════════════════════════════════════════════════════════════════════════
# FOOTER / CLOSING PAGE
# ══════════════════════════════════════════════════════════════════════════════
page_break(doc)
p_end = doc.add_paragraph()
p_end.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_end.paragraph_format.space_before = Pt(120)
r_end = p_end.add_run("End of Proposal")
r_end.bold = True
r_end.font.size  = Pt(16)
r_end.font.color.rgb = C_GREY

for line in [
    "SEQATO Software Solutions",
    "Development Partner Proposal — TSG 360 EMI  (Revised April 2026)",
    "Original Submission: 30th March 2026  |  Revised: April 2026",
    "CONFIDENTIAL — Not for distribution",
]:
    p_f = doc.add_paragraph()
    p_f.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_f = p_f.add_run(line)
    r_f.font.size  = Pt(10)
    r_f.font.color.rgb = C_GREY

# ══════════════════════════════════════════════════════════════════════════════
# SAVE
# ══════════════════════════════════════════════════════════════════════════════
out_path = r"C:\Sudeep\SEQATO Projects\TSG 360 EMI\SEQATO - TSG 360 EMI Development Partner Proposal.docx"
doc.save(out_path)
print(f"Master proposal document saved: {out_path}")
