"""
Generate: TSG 360 EMI — Review Meeting Q&A + Model Retraining Solution
"""
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from copy import copy

OUT = r'C:\Sudeep\SEQATO Projects\TSG 360 EMI\Review Meeting\TSG 360 EMI - Review Meeting Q&A + Retraining Solution.docx'
os.makedirs(os.path.dirname(OUT), exist_ok=True)

# ── colours ──────────────────────────────────────────────────────
BLUE   = RGBColor(0x1E, 0x6A, 0xC2)
TEAL   = RGBColor(0x00, 0x7A, 0x7A)
GREEN  = RGBColor(0x1B, 0x6E, 0x3A)
RED    = RGBColor(0xC6, 0x28, 0x28)
ORANGE = RGBColor(0xD8, 0x6B, 0x00)
DARK   = RGBColor(0x21, 0x21, 0x21)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
GRAY   = RGBColor(0x55, 0x55, 0x55)
PURPLE = RGBColor(0x5E, 0x35, 0xB1)

def shd(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    e = OxmlElement("w:shd")
    e.set(qn("w:val"), "clear"); e.set(qn("w:color"), "auto")
    e.set(qn("w:fill"), hex_color)
    tcPr.append(e)

def border(cell, color="CCCCCC"):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr()
    tcBdr = OxmlElement('w:tcBorders')
    for side in ('top','left','bottom','right'):
        b = OxmlElement(f'w:{side}')
        b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4')
        b.set(qn('w:color'), color)
        tcBdr.append(b)
    tcPr.append(tcBdr)

def h1(doc, text, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(17)
    r.font.color.rgb = color or BLUE

def h2(doc, text, color=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(12)
    r.font.color.rgb = color or DARK

def body(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.font.size = Pt(10)

def bullet(doc, text, level=0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent  = Inches(0.3 + level * 0.25)
    p.paragraph_format.space_before = Pt(1); p.paragraph_format.space_after = Pt(1)
    r = p.add_run(text); r.font.size = Pt(10)

def divider(doc, color="1E6AC2"):
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "4")
    b.set(qn("w:space"), "1"); b.set(qn("w:color"), color)
    pBdr.append(b); pPr.append(pBdr)
    p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(3)

def qa_block(doc, q_num, question, answer_lines, tag="", tag_color=None):
    """Render one Q&A block."""
    # Question row
    tbl = doc.add_table(rows=1, cols=1); tbl.style = "Table Grid"
    c = tbl.rows[0].cells[0]
    shd(c, "E8F0FB"); border(c, "1E6AC2")
    p = c.paragraphs[0]; p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(f"Q{q_num}  ")
    r1.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = BLUE
    r2 = p.add_run(question)
    r2.bold = True; r2.font.size = Pt(10); r2.font.color.rgb = DARK
    if tag:
        r3 = p.add_run(f"   [{tag}]")
        r3.font.size = Pt(8); r3.bold = True
        r3.font.color.rgb = tag_color or ORANGE

    doc.add_paragraph()
    # Answer
    tbl2 = doc.add_table(rows=1, cols=1); tbl2.style = "Table Grid"
    c2 = tbl2.rows[0].cells[0]
    shd(c2, "FAFAFA"); border(c2, "CCCCCC")
    first = True
    for line in answer_lines:
        if first:
            p2 = c2.paragraphs[0]; first = False
        else:
            p2 = c2.add_paragraph()
        p2.paragraph_format.space_before = Pt(1); p2.paragraph_format.space_after = Pt(2)
        p2.paragraph_format.left_indent  = Inches(0.1)
        if line.startswith("•"):
            r = p2.add_run(line); r.font.size = Pt(10)
        elif line.startswith("✓"):
            r = p2.add_run(line); r.font.size = Pt(10); r.font.color.rgb = GREEN
        elif line.startswith("⚠"):
            r = p2.add_run(line); r.font.size = Pt(10); r.font.color.rgb = ORANGE
        else:
            r = p2.add_run(line); r.font.size = Pt(10)
    doc.add_paragraph()

def section_banner(doc, text, bg="1E6AC2"):
    tbl = doc.add_table(rows=1, cols=1); tbl.style = "Table Grid"
    c = tbl.rows[0].cells[0]; shd(c, bg)
    p = c.paragraphs[0]
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(12); r.font.color.rgb = WHITE
    doc.add_paragraph()

# ═══════════════════════════════════════════════════════════════
doc = Document()
for sec in doc.sections:
    sec.page_width   = Inches(11.69); sec.page_height  = Inches(8.27)
    sec.left_margin  = Inches(0.85);  sec.right_margin  = Inches(0.85)
    sec.top_margin   = Inches(0.75);  sec.bottom_margin = Inches(0.75)
doc.styles["Normal"].font.name = "Calibri"

# ── Cover ─────────────────────────────────────────────────────────
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
r = p.add_run("TSG 360 EMI Platform"); r.bold = True; r.font.size = Pt(28); r.font.color.rgb = BLUE

p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run("Solution Architecture Review — Client Q&A Preparation")
r2.bold = True; r2.font.size = Pt(15); r2.font.color.rgb = DARK

p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = p3.add_run("Prepared by SEQATO Software Solutions  |  April 2026  |  CONFIDENTIAL")
r3.italic = True; r3.font.size = Pt(10); r3.font.color.rgb = GRAY

doc.add_paragraph()

tbl_cov = doc.add_table(rows=1, cols=1); tbl_cov.style = "Table Grid"
c = tbl_cov.rows[0].cells[0]; shd(c, "E3F2FD")
p_cov = c.paragraphs[0]
p_cov.paragraph_format.space_before = Pt(4); p_cov.paragraph_format.space_after = Pt(4)
r_c1 = p_cov.add_run("Purpose:  "); r_c1.bold = True; r_c1.font.size = Pt(10); r_c1.font.color.rgb = BLUE
r_c2 = p_cov.add_run(
    "This document lists the most likely questions TSG and the EMI client will raise during the "
    "Solution Architecture & Technical Design review meeting, with clear, plain-English answers. "
    "A dedicated section covers the AI Model Retraining with Client Data gap — including a "
    "proposed architecture addition for SEQATO's consideration before the meeting."
); r_c2.font.size = Pt(10)
doc.add_page_break()

# ── TOC ──────────────────────────────────────────────────────────
h1(doc, "Contents"); divider(doc)
toc = [
    ("A", "FCA Compliance & PS25/12 Questions  (Q1–Q7)"),
    ("B", "Data Security & Client Isolation Questions  (Q8–Q13)"),
    ("C", "AI Models — Accuracy, Cold Start & Explainability  (Q14–Q19)"),
    ("D", "Integration & Legacy Systems  (Q20–Q24)"),
    ("E", "Deployment, Uptime & Rollback  (Q25–Q29)"),
    ("F", "Commercial Tiers & Upgrades  (Q30–Q33)"),
    ("G", "Support, Ownership & Ongoing Operations  (Q34–Q37)"),
    ("H", "AI Model Retraining with Client Data — Gap & Proposed Solution"),
]
for num, title in toc:
    p = doc.add_paragraph()
    r1 = p.add_run(f"  {num}.  "); r1.bold = True; r1.font.size = Pt(10); r1.font.color.rgb = BLUE
    r2 = p.add_run(title); r2.font.size = Pt(10)
doc.add_page_break()

# ═══════════════════════════════════════════════════════════════
# SECTION A — FCA COMPLIANCE
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "A.  FCA Compliance & PS25/12 Questions", "1E6AC2")

qa_block(doc, 1,
    "How exactly does the platform prove it meets FCA PS25/12? What evidence can we give the FCA?",
    [
        "The platform produces three types of FCA evidence automatically:",
        "• Safeguarding Monthly Return — a 56-question FCA form that auto-fills from live data in under 1 second. "
          "Your compliance officer reviews and submits it. Every field is traceable back to a source transaction.",
        "• Resolution Pack — a signed PDF containing all safeguarding reconciliation evidence for any period. "
          "Produced in one click. Includes a digital signature and tamper-proof hash.",
        "• Audit Log Export — a 7-year, tamper-proof log of every action on the platform. "
          "Each entry is chained with a SHA-256 hash so any deletion or edit is mathematically detectable.",
        "✓ These three outputs directly satisfy the FCA's PS25/12 evidence requirements for safeguarding, "
          "reconciliation, and audit trail.",
    ],
    tag="CRITICAL", tag_color=RED
)

qa_block(doc, 2,
    "The PS25/12 deadline is 7 May 2026. What happens if something is not ready in time?",
    [
        "The six PS25/12 compliance modules (SAF-1, SAF-2, REC-1, REC-2, AUD-1, AUD-2) are the absolute "
          "first priority in the delivery plan — all six demo by 5 May 2026, two days before the FCA deadline.",
        "• Blue-Green deployment is used for these six modules — meaning if a release fails, the platform "
          "automatically reverts to the previous working version in under 60 seconds. The client is never left "
          "with a broken compliance module.",
        "• These modules run independently of Gold and Platinum features — a problem in the AI or Sales modules "
          "cannot affect safeguarding or reconciliation.",
        "⚠ If a critical defect is found after 7 May, the fallback is the previous Blue version, which was "
          "already in production and FCA-compliant.",
    ],
    tag="CRITICAL", tag_color=RED
)

qa_block(doc, 3,
    "How does the platform handle the daily 06:00 UK time safeguarding reconciliation deadline?",
    [
        "The reconciliation process is triggered automatically at a configurable time (default: 02:00 UK). "
          "It processes overnight batch files from BACS, Faster Payments, CHAPS, SEPA, Visa, and Mastercard.",
        "• The result — matched transactions, unmatched exceptions, and the final safeguarding coverage ratio — "
          "is written to Redis cache and available on the dashboard by the time staff arrive.",
        "• If the batch file is late or unavailable, the system alerts operations immediately and flags "
          "the reconciliation run as 'data unavailable' — it does not silently pass with incomplete data.",
        "✓ The 06:00 SLA is a monitored KPI visible on the main dashboard. Any breach of the SLA "
          "triggers an automatic alert to the RECONCILIATION_OFFICER role.",
    ]
)

qa_block(doc, 4,
    "How does the audit log work? Can our compliance team or the FCA verify it hasn't been tampered with?",
    [
        "The audit log is mathematically tamper-proof — it works similarly to a blockchain:",
        "• Every new entry is chained to the previous one using a SHA-256 cryptographic hash. "
          "If anyone deletes, edits, or inserts a row, the chain breaks and becomes detectable immediately.",
        "• The database is configured so that UPDATE and DELETE commands on the audit table are physically "
          "blocked — even the database administrator cannot modify historical records.",
        "• A nightly process verifies the entire hash chain and raises a CRITICAL alert if any gap is found.",
        "• All audit data is also shipped in real-time to a separate SIEM (security monitoring) system — "
          "so even if the main database were compromised, a separate copy exists.",
        "✓ Your compliance team can run the chain integrity check on demand via the Audit Evidence module.",
    ],
    tag="FCA EVIDENCE"
)

qa_block(doc, 5,
    "How does safeguarding breach prediction work, and what happens when a breach is detected?",
    [
        "The platform uses an ARIMA time-series model that analyses your safeguarding balance trends "
          "every 30 minutes and forecasts the coverage ratio hour-by-hour for the next 24 hours.",
        "• When the forecast shows the ratio will drop below your FCA-required minimum, it raises a "
          "BREACH_PREDICTED alert — not just when a breach has already happened, but before it does.",
        "• The alert is sent to your COMPLIANCE_OFFICER by email within 90 seconds. "
          "It includes the predicted shortfall amount, the three key factors driving the prediction "
          "(shown as percentages — e.g., 'FX rate movement: 42%, outbound payments volume: 35%'), "
          "and a recommended action.",
        "• Every prediction and its SHAP explanation is written to the audit log — so if the FCA asks "
          "'why did you not detect this breach earlier?', you have a timestamped, explainable record.",
        "✓ If the AI model fails for any reason, a rule-based fallback takes over immediately — "
          "no blank screens, no silent failures.",
    ]
)

qa_block(doc, 6,
    "PS25/12 requires a governance register. How does the Governance Hub satisfy this?",
    [
        "The Governance Hub has four tabs, each covering a specific PS25/12 governance requirement:",
        "• Tab 1 — Insurance & Guarantee Register: tracks all safeguarding instruments "
          "(insurance policies, bank guarantees) with expiry alerts.",
        "• Tab 2 — Acknowledgement Letters: logs all letters from banks confirming safeguarding "
          "account arrangements, with version history.",
        "• Tab 3 — Policies & Procedures: stores FCA-required policy documents with NLP-powered "
          "search ('what is our SAR threshold?') — answers retrieved from your own policy documents, "
          "not from an external AI.",
        "• Tab 4 — Third-Party Risk Register: tracks all payment scheme relationships, KYC/AML "
          "providers, and technology vendors — each with a risk rating and review date.",
        "✓ Every change to the register is audit-logged with the user, timestamp, and what changed.",
    ]
)

qa_block(doc, 7,
    "The FCA requires explainable AI decisions. How do you satisfy this for AML and risk scoring?",
    [
        "Every AI decision on the platform comes with a SHAP explanation — this is non-negotiable "
          "and built into every model.",
        "• SHAP stands for SHapley Additive exPlanations. In plain English: for every risk score or "
          "prediction, the system tells you which data points contributed how much to that score.",
        "• Example for a Wallet Detective AML alert: 'This wallet was flagged because: "
          "transaction velocity +58%, circular flow pattern +27%, geographic anomaly +15%.'",
        "• These explanations are stored in the audit log permanently. If the FCA asks 'why was this "
          "customer flagged?', your compliance officer can pull the exact explanation for that specific "
          "decision at that specific time.",
        "• The SHAP explanation is also shown even when the rule-based fallback fires — so there is "
          "never a situation where a decision is made with no explanation.",
    ],
    tag="FCA EXPLAINABILITY"
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION B — DATA SECURITY
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "B.  Data Security & Client Isolation Questions", "007A7A")

qa_block(doc, 8,
    "Where does our client data live? Is it shared with other EMI clients on the same platform?",
    [
        "Your data never leaves your own environment — and it is never shared with any other client.",
        "• The platform is deployed directly into your own cloud account (AWS, Azure, or GCP) or "
          "your own on-premise infrastructure. SEQATO and TSG run the deployment — but the servers, "
          "the database, and all data are yours.",
        "• Each client has a completely separate Kubernetes cluster — there is no shared database, "
          "no shared cache, and no shared application code at runtime between clients.",
        "• Critically, AI models are also trained per-client. We do not use one client's transaction "
          "data to improve models for another client. Each client's model is their own.",
        "✓ This is called a 'single-tenant, dedicated deployment' model — the strongest possible "
          "data isolation, and the model recommended by FCA for regulated financial data.",
    ],
    tag="DATA SOVEREIGNTY"
)

qa_block(doc, 9,
    "How is data encrypted? What happens to data at rest in the database and in transit?",
    [
        "All data is encrypted in two states:",
        "• At rest (in the database): All PII fields (names, dates of birth, addresses) are encrypted "
          "using AES-256 encryption inside the database itself. The encryption keys are managed by "
          "HashiCorp Vault — a dedicated secrets manager — and are never stored in application code "
          "or config files. Database backups are also encrypted.",
        "• In transit (over the network): All communication uses TLS 1.3 — the same standard your "
          "browser uses for HTTPS. This applies to internal service-to-service calls, not just "
          "external traffic. No data moves over plain HTTP anywhere on the platform.",
        "• Vault rotates the database password every 24 hours automatically — so even if credentials "
          "were somehow leaked, they would be invalid within a day.",
    ]
)

qa_block(doc, 10,
    "Who can access our data? How is access controlled?",
    [
        "Access is controlled by role — and roles are tightly defined:",
        "• COMPLIANCE_OFFICER: sees all risk scores, audit logs, FCA returns. Requires MFA. "
          "Can submit SARs.",
        "• RECONCILIATION_OFFICER: sees reconciliation runs and exceptions. Cannot access AML data.",
        "• ONBOARDING_OFFICER: can create and submit applications. Cannot see AML alerts.",
        "• ANALYST: sees dashboards and reconciliation exceptions. Cannot submit SARs or override decisions.",
        "• READ_ONLY: audit log and resolution packs only. Cannot make any changes.",
        "• SEQATO's own platform admin account: can manage users and tier config — but deliberately "
          "cannot read your transaction data. This is enforced at the database level, not just in the UI.",
        "✓ You manage your own users. SEQATO cannot add users to your platform — only your "
          "designated admin can do that.",
    ]
)

qa_block(doc, 11,
    "What security testing has been done? Has the platform been pen-tested?",
    [
        "Security is tested at three levels continuously:",
        "• Every code change: automated SAST (SonarQube static analysis), OWASP Dependency Check "
          "(known vulnerabilities in libraries), Trivy container scan, and Gitleaks (accidentally "
          "committed secrets). Any HIGH or CRITICAL finding blocks the release — it cannot be deployed.",
        "• Before go-live (7 May 2026): External penetration test by a CREST-certified security firm "
          "covering the OWASP API Top 10. All critical and high findings must be fixed before go-live.",
        "• Ongoing: Annual pen test; WAF (Cloudflare) blocks DDoS and known attack patterns in "
          "real-time; all security events stream to a SIEM for 24/7 monitoring.",
        "⚠ VAPT Pass 1 is scheduled 15–26 June 2026. Findings affecting PS25/12 modules will be "
          "remediated by 10 July 2026.",
    ],
    tag="SECURITY"
)

qa_block(doc, 12,
    "How do you prevent a rogue insider (SEQATO or TSG employee) from accessing or modifying our data?",
    [
        "Several controls work together to prevent insider threats:",
        "• SEQATO's platform admin role is deliberately prevented from reading client transaction data "
          "at the database level — it is not just an honour system, it is a technical enforcement.",
        "• The audit log is INSERT-ONLY — even the database administrator cannot delete or modify records. "
          "Any attempt to do so is detected via the hash chain and triggers a CRITICAL alert to your "
          "compliance officer.",
        "• All wallet freeze and SAR submission actions require 4-eyes approval — one person initiates, "
          "a different person approves. The two roles cannot be the same person.",
        "• Every action by every user is recorded with their user ID, timestamp, and IP address. "
          "Nothing is anonymous.",
        "✓ These controls are specifically designed to satisfy FCA requirements for insider threat "
          "prevention in PS25/12.",
    ]
)

qa_block(doc, 13,
    "What happens to our data if we stop using the platform?",
    [
        "Because the platform runs in your own infrastructure, you retain full ownership of all data "
          "at all times — including if you stop using the service.",
        "• Your database, your object storage (documents, audit packs), and your audit logs are all "
          "in your own cloud account. SEQATO does not hold a copy of your data.",
        "• FCA requires 7 years of audit log retention — the platform handles this automatically with "
          "a tiered storage policy (active storage for 2 years, cold archive for years 3–7).",
        "• On offboarding, SEQATO provides a data export package and removes our own tooling access "
          "from your environment. You keep everything.",
    ]
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION C — AI MODELS
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "C.  AI Models — Accuracy, Cold Start & Explainability", "5E35B1")

qa_block(doc, 14,
    "The AI models need data to work. How do they function on day one when we have no client data?",
    [
        "This is the 'cold start' problem and every model has a defined strategy for it:",
        "• Safeguarding Breach Predictor (SAF-1): starts with synthetic time-series data that mimics "
          "typical EMI safeguarding patterns. Within 2 weeks of live data, it switches to your own patterns.",
        "• Wallet Detective (AI-1): starts with synthetic transaction graphs containing known AML patterns "
          "(circular flows, micro-splitting). These are industry-standard patterns, not guesses.",
        "• Merchant Risk (AI-2): does not need client data at all to start — it uses public web data, "
          "Companies House, and external signals. Day-1 scores are fully functional.",
        "• Churn Predictor (AI-3): starts with synthetic customer behaviour patterns. Needs 60–90 days "
          "of your actual login and transaction data before predictions become client-specific.",
        "• Upsell Recommender (SAL-1): starts with product adoption patterns across the industry. "
          "Personalises after 90 days.",
        "⚠ For the first 30–60 days, some predictions are based on industry patterns rather than "
          "your specific client behaviour. SHAP explanations will tell you which data source was used.",
    ],
    tag="AI COLD START"
)

qa_block(doc, 15,
    "How do the AI models improve over time? Do they retrain automatically?",
    [
        "Models go through a controlled lifecycle — they do not retrain unchecked:",
        "• A retraining trigger fires when: model accuracy drops by more than 5%, significant data "
          "drift is detected in inputs, 500+ new labelled examples accumulate, or triggered manually "
          "by SEQATO's ML engineer.",
        "• The retrained model goes through Staging → Shadow Mode → Production before any user sees it.",
        "• Shadow Mode specifically means the new model runs silently alongside the live model for "
          "2 weeks — its predictions are logged but not shown. Only if accuracy exceeds the current "
          "model does it promote to production.",
        "• Every model version is logged in MLflow with its accuracy metrics, training date, and the "
          "data it was trained on. You can see the version currently serving any prediction.",
        "⚠ Note: the detailed flow for retraining using your own labelled client data is covered "
          "separately in Section H of this document — it is a known gap in the current architecture "
          "that SEQATO is proposing to address.",
    ],
    tag="SEE SECTION H"
)

qa_block(doc, 16,
    "What if an AI model gives a wrong prediction? What is the fallback?",
    [
        "Every single AI model on the platform has a rule-based fallback. There are no blank screens:",
        "• If the ARIMA breach predictor fails: the last cached forecast is shown with a 'data may be "
          "stale' warning. A rule-based threshold check continues to run.",
        "• If the Wallet Detective graph model fails: rule-based velocity and amount thresholds "
          "continue to generate alerts.",
        "• If the Merchant DNA model is unavailable: the deterministic rule-based score is shown "
          "with 'DNA score pending' — compliance officers can still action the risk.",
        "• If the LLM for SAR generation fails: a blank SAR template is shown for manual completion — "
          "the compliance officer is never blocked from submitting a SAR.",
        "✓ The platform never relies on AI as a single point of failure for any compliance-critical action.",
    ]
)

qa_block(doc, 17,
    "How do we know if the Wallet Detective is flagging the right wallets? Can we trust the AML scores?",
    [
        "Trust is built through transparency, not black boxes:",
        "• Every alert comes with a SHAP explanation showing exactly which transaction patterns "
          "triggered the alert and how much each one contributed.",
        "• The Wallet Detective cannot freeze a wallet unilaterally — it raises an alert, which an "
          "ANALYST reviews. The ANALYST initiates a freeze, and a COMPLIANCE_OFFICER must approve it. "
          "Two people must agree before any action is taken.",
        "• All alerts are written to an INSERT-ONLY alerts table — alerts cannot be suppressed or "
          "deleted. If an insider tried to hide an alert, it would be detected.",
        "• You can tune the detection thresholds through the Scenario Lab — and every threshold "
          "change is audit-logged.",
        "✓ The AML scoring is a decision-support tool. The compliance officer always makes the "
          "final call.",
    ]
)

qa_block(doc, 18,
    "Is the AI making decisions about our customers automatically, or do humans review everything?",
    [
        "The AI provides recommendations — humans make all regulated decisions. This is by design:",
        "• Onboarding classification (A/B/C): the AI does the KYC and AML checks and suggests a "
          "result, but the onboarding officer reviews and can override with a mandatory reason. "
          "A compliance officer must approve any override of a high-risk (C) classification.",
        "• Wallet freeze: the AI flags the wallet, a human initiates the freeze, a second human "
          "approves it.",
        "• SAR submission: the AI drafts the SAR narrative, the compliance officer reviews and edits "
          "it, and a second compliance officer approves the submission.",
        "• No automated action affects a customer's account without at least one human review.",
        "✓ This satisfies both FCA PS25/12 requirements and GDPR Article 22 (no solely automated "
          "decisions with significant effects).",
    ],
    tag="GDPR ART 22"
)

qa_block(doc, 19,
    "How is churn prediction used? Can the Sales team see compliance data to make decisions?",
    [
        "The Sales module is completely isolated from compliance data by design — this is a strict "
          "architectural rule, not just a UI setting:",
        "• The SALES_MANAGER role can see churn scores, revenue opportunities, and upsell "
          "recommendations. They cannot see AML alerts, SAR reports, safeguarding coverage, or "
          "reconciliation exceptions.",
        "• Churn probability is derived purely from commercial signals: login frequency, transaction "
          "volume trends, product usage patterns. It does not use AML risk scores or compliance "
          "case data.",
        "• Upsell recommendations are generated by a collaborative filtering model: 'customers with "
          "similar behaviour adopted FX Hedging — here is the projected revenue and conversion "
          "probability.'",
        "✓ Commercial and compliance data never mix. This satisfies information barrier requirements "
          "under FCA SYSC.",
    ]
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION D — INTEGRATIONS
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "D.  Integration & Legacy Systems Questions", "E65C00")

qa_block(doc, 20,
    "How does the platform connect to our existing payment scheme files (BACS, Faster Payments, CHAPS etc.)?",
    [
        "The platform supports four connection methods — whichever your current setup uses:",
        "• SFTP (most common): nightly settlement files dropped to a secure SFTP server. The platform "
          "picks them up, validates, and processes them automatically.",
        "• REST/Webhook: for real-time transaction feeds. Useful for Faster Payments and card scheme "
          "real-time notifications.",
        "• JDBC: if your settlement data lives in an existing database, the platform can poll it "
          "directly using a read-only database connection — no changes to your existing system.",
        "• Message Queue (ActiveMQ/IBM MQ): if you already publish events to a message broker.",
        "• The connection type is configured per-client in a simple YAML configuration file. "
          "Changing from SFTP to REST later requires only a configuration change, not a code change.",
        "✓ All four methods normalise data to the same internal format — the compliance modules "
          "are completely independent of how the data arrived.",
    ]
)

qa_block(doc, 21,
    "Which KYC and AML providers does the platform support? Can we use our existing provider?",
    [
        "The platform is provider-agnostic by design. The KYC and AML provider is configured per-client:",
        "• Pre-integrated providers (tested and ready): Onfido (KYC), Elliptic (AML/crypto), "
          "Passfort, Red Flag Alert, Experian.",
        "• Custom provider: if you have an existing contract with a different provider, we can "
          "build an adapter for them. This requires only a new adapter class — no changes to the "
          "onboarding domain logic.",
        "• Switching providers later: because KYC/AML providers connect via named ports (clean "
          "interface), switching requires swapping the adapter only — not rebuilding the onboarding flow.",
        "• Companies House and HMRC APIs are used for free business verification — these do not "
          "require a third-party contract.",
    ]
)

qa_block(doc, 22,
    "What happens if a KYC or AML provider is down during an onboarding application?",
    [
        "The platform handles provider outages without breaking the onboarding flow:",
        "• Each KYC and AML provider call is wrapped in a circuit breaker (Resilience4j). If the "
          "provider is unavailable after 3 retries, the circuit opens.",
        "• The onboarding application moves to a 'provider unavailable' state — it is not rejected "
          "or abandoned. The applicant sees a 'checking in progress' message.",
        "• When the provider recovers, the pending checks are retried automatically.",
        "• Your onboarding officer is notified of the delay, and the check is flagged in the "
          "audit log so there is a clear record of why the decision was delayed.",
        "✓ This prevents a third-party outage from blocking your onboarding pipeline.",
    ]
)

qa_block(doc, 23,
    "How does FX rate data feed into safeguarding calculations?",
    [
        "The platform fetches live FX rates from an external provider every 15 minutes and caches "
          "them in Redis:",
        "• If your safeguarding pool holds GBP, EUR, and USD, the coverage ratio is recalculated "
          "using the latest FX rates after every reconciliation run and every 15 minutes in between.",
        "• If the FX rate provider is unavailable, the last known rates are used with a 'rates may "
          "be stale' warning on the dashboard — the safeguarding calculation continues.",
        "• The FX rate used for every coverage calculation is stored in the audit log — so if the "
          "FCA asks 'what exchange rate did you use on 3 March at 14:00?', you have the exact answer.",
    ]
)

qa_block(doc, 24,
    "Can we connect to Open Banking to pull live safeguarding account balances from our bank?",
    [
        "Yes — the platform supports Open Banking connectivity where the client has enabled it:",
        "• Open Banking pulls live safeguarding account balances directly from your bank, removing "
          "the manual process of uploading bank statements.",
        "• This is an optional configuration — activated in the client values file if you have an "
          "Open Banking relationship with your safeguarding bank.",
        "• The balance is pulled via REST/webhook and used in the real-time coverage ratio calculation.",
        "⚠ Open Banking coverage varies by bank. If your safeguarding bank does not support Open "
          "Banking, the SFTP bank statement upload is used instead.",
    ]
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION E — DEPLOYMENT
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "E.  Deployment, Uptime & Rollback Questions", "37474F")

qa_block(doc, 25,
    "What is the guaranteed uptime? What is the SLA?",
    [
        "The platform is designed for 99.95% uptime, which equates to less than 4.5 hours of "
          "downtime per year.",
        "• The platform runs across multiple availability zones — if one data centre has a problem, "
          "the other zones keep the platform running without any action needed from you.",
        "• The safeguarding reconciliation result is guaranteed to be available by 06:00 UK time every day.",
        "• Each microservice runs with a minimum of 2-3 replicas — if one pod crashes, the others "
          "continue serving traffic while the crashed pod restarts automatically.",
        "✓ The specific SLA terms will be confirmed in the MSA. The architecture is designed "
          "to support 99.95%.",
    ]
)

qa_block(doc, 26,
    "How are software updates deployed? Will there be downtime when you release a new version?",
    [
        "The PS25/12 compliance modules use Blue-Green deployment — zero downtime releases:",
        "• Blue = currently live. Green = new version being deployed.",
        "• Both run simultaneously. Smoke tests run against Green.",
        "• Traffic switches to Green in one step. If any health check fails within 60 seconds, "
          "traffic automatically reverts to Blue.",
        "• Blue stays warm for 10 minutes before being shut down — giving a full safety window.",
        "For non-compliance features (AI, Onboarding, Sales), Canary deployment is used:",
        "• 10% of traffic goes to the new version first. If error rates are fine after 5 minutes, "
          "it goes to 50%, then 100%. Any error spike automatically reverts.",
        "✓ In both cases: if a user is mid-transaction when a deployment happens, their session "
          "completes on the old version. There is no mid-transaction disruption.",
    ]
)

qa_block(doc, 27,
    "What happens if a deployment goes wrong and causes a critical bug in production?",
    [
        "For PS25/12 modules: automatic rollback in under 60 seconds.",
        "• The health gate monitors the new version for 60 seconds after traffic switches. "
          "If any check fails (error rate, latency, liveness), the old version is automatically "
          "reinstated — no human action required.",
        "• The rollback is logged to the audit trail so there is a clear record of what happened "
          "and when.",
        "For non-compliance modules: Canary deployment means a bad release only affects 10% of "
          "traffic before it is caught and reversed.",
        "• All deployment history is visible in ArgoCD — you can see every deployment, its "
          "status, and who approved it.",
        "✓ The architecture makes it physically impossible for a broken PS25/12 module to stay "
          "in production longer than 60 seconds.",
    ]
)

qa_block(doc, 28,
    "How do database schema changes work? Can a bad migration corrupt our database?",
    [
        "Database migrations are versioned and tested, and a failure cannot corrupt the database:",
        "• Flyway manages all schema changes. Each migration is a numbered SQL file "
          "(e.g., V15__add_wallet_cluster.sql).",
        "• Migrations are additive only — we never DROP a table or column. Old data is never deleted.",
        "• If a migration script fails, the pod fails its readiness probe and ArgoCD automatically "
          "rolls back the deployment. The database schema is unchanged because Flyway "
          "uses transactions — a failed migration is rolled back entirely.",
        "✓ You cannot end up in a state where the application code expects a new schema that "
          "partially applied.",
    ]
)

qa_block(doc, 29,
    "What happens if Kafka (the event bus) goes down?",
    [
        "The platform is designed to survive a Kafka outage without data loss:",
        "• Kafka runs as a 3-broker cluster across different availability zones. All messages require "
          "at least 2 brokers to acknowledge a write — so one broker failing does not lose data.",
        "• If Kafka is completely unavailable: the inbound data adapters buffer incoming files locally "
          "(in memory with disk overflow). They replay the buffer when Kafka recovers.",
        "• Critically — the database is always written BEFORE the Kafka event is published. "
          "If Kafka fails after the DB write, the data is safe in the database and the event can "
          "be replayed from the Transactional Outbox.",
        "• Any failed event goes to a Dead Letter Queue with a HIGH alert to operations. "
          "Events in the DLQ can be manually replayed after the root cause is fixed.",
        "✓ Zero data loss in a Kafka outage.",
    ]
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION F — COMMERCIAL TIERS
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "F.  Commercial Tiers & Upgrade Questions", "006064")

qa_block(doc, 30,
    "What is the difference between Silver, Gold, and Platinum? Which modules are in each tier?",
    [
        "Silver (£81K/yr) — FCA mandatory compliance, forms the foundation for all tiers:",
        "• Safeguarding Monitor + Breach Predictor  |  Safeguarding Reconciliation Engine  |  "
          "Scheme Reconciliation (BACS, FPS, CHAPS, SEPA, Visa, MC)  |  Audit Evidence Generator  "
          "  |  Resolution Pack  |  Governance Hub  |  Intelligence Hub Dashboard",
        "",
        "Gold (£162K/yr) — adds EMI Intelligence and Onboarding:",
        "• Wallet Detective (AML graph clustering)  |  Merchant Risk Analyser  |  "
          "Full Onboarding Suite (KYC/AML wizard, 13 automated checks, UBO mapping)",
        "",
        "Platinum (£324K/yr) — adds AI Co-Pilot, Sales, and advanced governance:",
        "• Compliance Co-pilot (SAR generator, AML case workflow)  |  Regulatory Change Scanner  "
          "  |  Churn Predictor  |  Upsell Engine + Campaign Launch  |  Scenario Lab / Threshold Settings",
    ]
)

qa_block(doc, 31,
    "If we start on Silver and later want to upgrade to Gold, what does that involve?",
    [
        "Upgrading is a single configuration change — not a re-implementation:",
        "• A one-line change in the client configuration file: `tier: silver` → `tier: gold`.",
        "• This change is committed to Git → ArgoCD picks it up automatically → Gold pods are "
          "deployed alongside the existing Silver pods → Gold database migrations run → "
          "Kong activates the Gold API routes.",
        "• Total upgrade time: approximately 5 minutes. Silver modules are unaffected during the upgrade.",
        "• There is no data migration, no downtime, and no code change required.",
        "✓ The tier mechanism is built into the Kubernetes deployment configuration — it is not "
          "just a licence key.",
    ]
)

qa_block(doc, 32,
    "We want to do onboarding but not wallet detective. Can we buy modules separately?",
    [
        "Gold is a bundle — the five Gold modules are deployed together, not individually.",
        "• Onboarding (OB-1/2/3), Wallet Detective (AI-1), and Merchant Risk (AI-2) are all "
          "deployed as part of Gold. You cannot purchase just Onboarding without the others.",
        "• However, RBAC controls which features your staff can access. If you do not want your "
          "team using Wallet Detective yet, the COMPLIANCE_OFFICER role for that feature "
          "can simply not be assigned to anyone.",
        "⚠ This is a commercial decision between TSG and the client. The architecture supports "
          "feature-flag-style RBAC gating if TSG decides to offer individual module pricing "
          "in the future.",
    ]
)

qa_block(doc, 33,
    "How are rate limits configured? Can a large enterprise client get higher limits?",
    [
        "Rate limits have defaults but are fully configurable per client:",
        "• Default: 1,000 requests per minute per client (overall) and 100 requests per minute "
          "per endpoint.",
        "• Enterprise clients can have this raised — for example to 5,000 requests per minute — "
          "via a Helm configuration change. No code change is needed.",
        "• Rate limits are enforced by Kong API Gateway and are separate per client. "
          "One client's high-volume usage cannot affect another client's performance.",
    ]
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION G — SUPPORT & OPERATIONS
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "G.  Support, Ownership & Ongoing Operations Questions", "4A148C")

qa_block(doc, 34,
    "After go-live, who is responsible for maintaining the platform? Who do we call if it breaks?",
    [
        "SEQATO manages the platform infrastructure and application layer on behalf of TSG. "
          "TSG is the primary point of contact for the EMI client.",
        "• SEQATO monitors the platform 24/7 using Prometheus and Grafana dashboards. "
          "Automated alerts page the on-call engineer for any CRITICAL event.",
        "• SLA response times (to be confirmed in MSA): CRITICAL = 15 minutes / HIGH = 2 hours / "
          "MEDIUM = next business day.",
        "• SEQATO's DevOps team handles all deployments, upgrades, certificate renewals, and "
          "security patches. The client does not need dedicated DevOps staff for the platform.",
        "⚠ The specific support model, SLA tiers, and escalation paths will be defined in the "
          "Master Services Agreement between TSG and the client.",
    ]
)

qa_block(doc, 35,
    "How are security patches and library upgrades handled?",
    [
        "Security patches follow the same automated CI/CD pipeline as all other changes:",
        "• Trivy scans every container image on every build and on a nightly schedule. "
          "Any HIGH/CRITICAL CVE triggers an immediate alert to SEQATO's security team.",
        "• OWASP Dependency Check runs on every PR — vulnerable libraries block the merge.",
        "• Critical security patches are prioritised and deployed within the agreed SLA "
          "using the Blue-Green/Canary pipeline — patches do not require downtime.",
        "• You receive a security bulletin for any CVE that affects your deployment.",
    ]
)

qa_block(doc, 36,
    "Can we see deployment history? How do we know what version is running right now?",
    [
        "Full deployment transparency is provided through ArgoCD and the audit log:",
        "• ArgoCD shows the real-time desired state (from Git) vs the actual running state "
          "(in your cluster). Any difference is visible immediately.",
        "• Every deployment is logged with: version number, deployer, timestamp, and outcome "
          "(success / rolled back).",
        "• The running version of each microservice is visible in the ArgoCD UI and on "
          "the Grafana operational dashboard.",
        "• You can see the full history of all deployments, who approved them (4-eyes required "
          "for production), and any rollbacks.",
    ]
)

qa_block(doc, 37,
    "How does the platform handle the FCA's requirement for board-level reporting?",
    [
        "The Audit Evidence Generator (AUD-1) produces board-level reports:",
        "• Board-Level PDF: one-click export covering safeguarding coverage trend, reconciliation "
          "exception summary, governance compliance score, and outstanding risk items.",
        "• FCA Monthly Return: auto-populated from live data with all 56 questions pre-filled. "
          "The compliance officer reviews and submits.",
        "• Resolution Pack: full evidence pack for any period, with all supporting transactions "
          "and a signed PDF — suitable for FCA inspection.",
        "✓ All reports are produced from the same data source as the operational dashboard — "
          "there is no separate 'reporting database' that could get out of sync.",
    ]
)

doc.add_page_break()
# ═══════════════════════════════════════════════════════════════
# SECTION H — MODEL RETRAINING GAP + SOLUTION
# ═══════════════════════════════════════════════════════════════
section_banner(doc, "H.  AI Model Retraining with Client Data — Gap & Proposed Solution", "B71C1C")

h2(doc, "The Gap Identified")
body(doc,
    "The current architecture (§6.2 MLflow Lifecycle) describes four lifecycle stages: "
    "Staging → Shadow Mode → Production → Retrain Trigger. It also describes the retrain triggers "
    "(accuracy drop >5%, data drift, 500+ new samples). However, it does not specify:"
)
for pt in [
    "1.  How labelled training data is collected from the client's live environment",
    "2.  Who provides the labels (e.g., who confirms a wallet cluster is genuinely suspicious?)",
    "3.  Where labelled data is stored, and how it is isolated per client",
    "4.  What GDPR/DPA 2018 / FCA data processing controls govern its use",
    "5.  The minimum dataset size and validation gate before a client-specific model replaces the base model",
    "6.  How the retraining pipeline runs inside the client's own environment (Platinum namespace)",
]:
    bullet(doc, pt)

doc.add_paragraph()
h2(doc, "Proposed Architecture Addition: Client Data Retraining Pipeline")
body(doc,
    "The following additions are proposed for the architecture document. All components run "
    "inside the client's own Platinum namespace — no training data leaves the client's environment."
)
doc.add_paragraph()

# Component table
h2(doc, "New Components Required")
comp_rows = [
    ("model_feedback_log table\n(per Gold/Platinum schema)",
     "Stores labelled outcomes for retraining. Each row: prediction_id, model_name, "
     "predicted_value, actual_outcome (label), labelled_by (user ID), labelled_at, "
     "label_source (ANALYST_CONFIRMED / AUTO_DERIVED / RULE_OVERRIDE). "
     "INSERT-ONLY — immutable training records."),
    ("FeedbackCollectionUseCase\n(per AI service)",
     "When a compliance officer confirms an AML alert (real or false positive), "
     "freezes a wallet, closes a case, or overrides an onboarding decision, "
     "the outcome is written to model_feedback_log automatically. "
     "No manual labelling workflow — labels are derived from existing compliance actions."),
    ("model-trainer pod\n(Platinum namespace)",
     "A Kubernetes Job (not a Deployment — runs on schedule, not always-on). "
     "Triggered by model.retrain.triggered Kafka event. "
     "Reads from model_feedback_log, filters by minimum sample thresholds, "
     "trains new model version, logs to MLflow, packages as artefact."),
    ("RetrainGate (MLflow Stage Gate)",
     "Before promoting to Shadow Mode: accuracy must exceed current production model "
     "by at least 2% on a held-out validation set. 4-eyes approval required "
     "(ML_ENGINEER initiates, second ML_ENGINEER approves). "
     "Gate failure → model stays in Staging for further data accumulation."),
    ("Shadow Mode Runner\n(model-trainer pod variant)",
     "Runs new model in parallel for 2 weeks. Predictions logged but not shown to users. "
     "Compares new vs old model on live data daily. "
     "Auto-promotes to Production if new model outperforms old by ≥2% consistently. "
     "Auto-retires to Staging if new model underperforms."),
]
tbl = doc.add_table(rows=1 + len(comp_rows), cols=2)
tbl.style = "Table Grid"
for ci, hdr in enumerate(["Component", "Purpose & Detail"]):
    c = tbl.rows[0].cells[ci]
    c.paragraphs[0].add_run(hdr).bold = True
    c.paragraphs[0].runs[0].font.color.rgb = WHITE
    c.paragraphs[0].runs[0].font.size = Pt(9)
    shd(c, "B71C1C"); border(c)
for ri, (comp, detail) in enumerate(comp_rows):
    bg = "FFF3F3" if ri % 2 == 0 else "FFFFFF"
    c0 = tbl.rows[ri+1].cells[0]; c1 = tbl.rows[ri+1].cells[1]
    r0 = c0.paragraphs[0].add_run(comp); r0.font.size = Pt(9); r0.bold = True
    r1 = c1.paragraphs[0].add_run(detail); r1.font.size = Pt(9)
    shd(c0, bg); shd(c1, bg); border(c0); border(c1)
doc.add_paragraph()

# Label sources
h2(doc, "How Labels Are Collected (No Manual Labelling Workflow)")
body(doc,
    "Labels are derived automatically from existing compliance officer actions — "
    "no separate labelling interface is needed:"
)
label_rows = [
    ("Wallet Detective (AI-1)",
     "Alert confirmed → ANALYST marks 'Confirmed Suspicious' → label=POSITIVE\n"
     "Alert dismissed → ANALYST marks 'False Positive' → label=NEGATIVE\n"
     "Wallet frozen → implicit label=POSITIVE for all cluster members"),
    ("Merchant Risk (AI-2)",
     "Risk score accepted → no action taken within 30 days → label=CORRECT\n"
     "Risk score overridden by COMPLIANCE_OFFICER → label=INCORRECT (with new score as target)"),
    ("Onboarding (AI-1/2 checks)",
     "Decision A/B/C accepted → label=CORRECT\n"
     "Decision overridden (4-eyes) → label=INCORRECT (actual decision = label)"),
    ("Churn Predictor (AI-3)",
     "Customer predicted to churn: if they churn within 90 days → label=CORRECT\n"
     "Customer predicted to churn: if they stay → label=FALSE_POSITIVE (after 90-day window)"),
    ("SAF-1 Breach Predictor",
     "Breach predicted and breach occurred → label=TRUE_POSITIVE\n"
     "Breach predicted and no breach → label=FALSE_POSITIVE (triggers threshold review)"),
]
tbl2 = doc.add_table(rows=1 + len(label_rows), cols=2)
tbl2.style = "Table Grid"
for ci, hdr in enumerate(["Model", "Label Collection Logic"]):
    c = tbl2.rows[0].cells[ci]
    c.paragraphs[0].add_run(hdr).bold = True
    c.paragraphs[0].runs[0].font.color.rgb = WHITE
    c.paragraphs[0].runs[0].font.size = Pt(9)
    shd(c, "37474F"); border(c)
for ri, (model, logic) in enumerate(label_rows):
    bg = "F5F5F5" if ri % 2 == 0 else "FFFFFF"
    c0 = tbl2.rows[ri+1].cells[0]; c1 = tbl2.rows[ri+1].cells[1]
    r0 = c0.paragraphs[0].add_run(model); r0.font.size = Pt(9); r0.bold = True
    r1 = c1.paragraphs[0].add_run(logic); r1.font.size = Pt(9)
    shd(c0, bg); shd(c1, bg); border(c0); border(c1)
doc.add_paragraph()

# Minimum thresholds
h2(doc, "Minimum Sample Thresholds Before Retraining (Proposed)")
thresh_rows = [
    ("Wallet Detective (GNN)",     "500 labelled wallet alerts (mix of TP and FP)", "90 days typical"),
    ("Merchant Risk (Random Forest)","300 merchant risk outcomes",                   "60 days typical"),
    ("Churn Predictor (XGBoost)",   "200 churned + 200 retained customers",          "90 days minimum"),
    ("SAF-1 Breach Predictor (ARIMA)","30 days of live coverage data",              "30 days"),
    ("Onboarding checks",           "100 completed onboarding decisions",            "30–45 days"),
]
tbl3 = doc.add_table(rows=1 + len(thresh_rows), cols=3)
tbl3.style = "Table Grid"
for ci, hdr in enumerate(["Model", "Minimum Labelled Samples", "Typical Time to Threshold"]):
    c = tbl3.rows[0].cells[ci]
    c.paragraphs[0].add_run(hdr).bold = True
    c.paragraphs[0].runs[0].font.color.rgb = WHITE
    c.paragraphs[0].runs[0].font.size = Pt(9)
    shd(c, "1B5E20"); border(c)
for ri, row in enumerate(thresh_rows):
    bg = "F1F8E9" if ri % 2 == 0 else "FFFFFF"
    for ci, val in enumerate(row):
        c = tbl3.rows[ri+1].cells[ci]
        r = c.paragraphs[0].add_run(val); r.font.size = Pt(9)
        shd(c, bg); border(c)
doc.add_paragraph()

# GDPR section
h2(doc, "Data Governance & Legal Basis for Using Client Data in Retraining")
for pt in [
    "Legal basis: Article 6(1)(b) GDPR — processing necessary for the performance of a contract "
      "(the platform contract requires AI models to improve in accuracy over time).",
    "DPA 2018 Schedule 1: legitimate interests assessment completed — client data used only to "
      "improve models serving that same client. No cross-client data use.",
    "Data stays in the client's own environment — model_feedback_log is in the client's PostgreSQL "
      "schema. Training job runs in the client's Platinum namespace. No data sent to SEQATO servers.",
    "Retention: model_feedback_log entries retained for the model's active lifetime + 12 months. "
      "Deleted after model is retired. Governed by the same 7-year FCA retention policy as audit_log "
      "(labels for compliance decisions — SAR, wallet freeze — are FCA audit evidence).",
    "Client consent: covered in the Data Processing Agreement (DPA) schedule to the MSA. "
      "Clients can opt out of AI retraining — the platform falls back to base models.",
]:
    bullet(doc, f"• {pt}")
doc.add_paragraph()

# New Kafka topic
h2(doc, "New Kafka Topic Required: model.feedback.collected")
body(doc,
    "A new Silver-tier Kafka topic model.feedback.collected is proposed, published when a "
    "compliance officer confirms or dismisses an AI output:"
)
bullet(doc, "Producer: any AI-consuming service (wallet-detective, onboarding-svc, merchant-risk, safeguarding-svc)")
bullet(doc, "Consumer: model-trainer pod (Platinum) — accumulates into model_feedback_log")
bullet(doc, "Schema: { predictionId, modelName, modelVersion, predictedValue, actualOutcome, labelSource, labelledBy, labelledAt }")
bullet(doc, "Tier: Platinum (model-trainer only runs in Platinum; Silver and Gold produce events, trainer pod activates at Platinum)")
doc.add_paragraph()

# Summary
h2(doc, "Summary: What Changes in the Architecture Document")
sum_rows = [
    ("Add §6.7",        "Model Feedback & Retraining with Client Data",
     "New section describing FeedbackCollectionUseCase, model_feedback_log table, "
     "model-trainer Kubernetes Job, RetrainGate, and Shadow Mode Runner."),
    ("Update §5.2",     "Kafka Topic Table",
     "Add model.feedback.collected topic (Silver producer, Platinum consumer)."),
    ("Update §7.3",     "Platinum Schemas",
     "Add model_feedback_log table to the cases/platinum schema."),
    ("Update §6.2",     "MLflow Lifecycle",
     "Clarify that Shadow Mode and Production promotion use client-labelled data "
     "from model_feedback_log, not just accuracy metrics from synthetic data."),
    ("Add to §11 ADR",  "Decision Log",
     "Record decision: per-client model retraining using compliance officer feedback "
     "as implicit labels. Rationale: eliminates need for manual labelling workflow; "
     "labels are authoritative (based on actual regulatory decisions)."),
]
tbl4 = doc.add_table(rows=1 + len(sum_rows), cols=3)
tbl4.style = "Table Grid"
for ci, hdr in enumerate(["Section", "Title", "Change"]):
    c = tbl4.rows[0].cells[ci]
    c.paragraphs[0].add_run(hdr).bold = True
    c.paragraphs[0].runs[0].font.color.rgb = WHITE
    c.paragraphs[0].runs[0].font.size = Pt(9)
    shd(c, "1E6AC2"); border(c)
for ri, row in enumerate(sum_rows):
    bg = "EEF3FB" if ri % 2 == 0 else "FFFFFF"
    for ci, val in enumerate(row):
        c = tbl4.rows[ri+1].cells[ci]
        r = c.paragraphs[0].add_run(val); r.font.size = Pt(9)
        if ci == 0: r.bold = True
        shd(c, bg); border(c)
doc.add_paragraph()

body(doc,
    "Note: These additions do not require new stories in the Detailed Task List for Phase 1 delivery. "
    "model_feedback_log schema can be added to the existing S0-4 Flyway migration. "
    "FeedbackCollectionUseCase is a small addition to each AI service (1–2 days per service, "
    "can be added as sub-tasks within existing stories). The model-trainer pod and Shadow Mode Runner "
    "are Platinum-only and can be delivered as part of the AI-3 / GOV-3 stories or as a new "
    "Phase 2 story (RETRAIN-1) post Phase 1 go-live."
)

doc.save(OUT)
print(f"Saved: {OUT}")
