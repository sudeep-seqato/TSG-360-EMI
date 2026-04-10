import json, random, string

def uid():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=12))

def rect(id, x, y, w, h, stroke, bg, sw=2, rough=1, dash="solid"):
    return {
        "id": id, "type": "rectangle",
        "x": x, "y": y, "width": w, "height": h, "angle": 0,
        "strokeColor": stroke, "backgroundColor": bg, "fillStyle": "solid",
        "strokeWidth": sw, "strokeStyle": dash, "roughness": rough,
        "opacity": 100, "groupIds": []
    }

def text(id, x, y, w, h, content, size=13, color="#1e1e1e", align="center", bold=False, italic=False):
    return {
        "id": id, "type": "text",
        "x": x, "y": y, "width": w, "height": h, "angle": 0,
        "strokeColor": color, "backgroundColor": "transparent", "fillStyle": "solid",
        "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0,
        "opacity": 100, "groupIds": [],
        "text": content, "fontSize": size, "fontFamily": 5,
        "textAlign": align, "verticalAlign": "middle",
        "containerId": None, "originalText": content
    }

def arrow(id, x, y, pts, color="#495057", sw=2, dash="solid", label=None):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    w = max(xs) - min(xs)
    h = max(ys) - min(ys)
    el = {
        "id": id, "type": "arrow",
        "x": x, "y": y, "width": w, "height": h, "angle": 0,
        "strokeColor": color, "backgroundColor": "transparent", "fillStyle": "solid",
        "strokeWidth": sw, "strokeStyle": dash, "roughness": 1,
        "opacity": 100, "groupIds": [],
        "points": pts,
        "startArrowhead": None, "endArrowhead": "arrow",
        "startBinding": None, "endBinding": None, "lastCommittedPoint": None
    }
    return el

def line(id, x1, y1, x2, y2, color="#adb5bd", sw=1, dash="dashed"):
    return arrow(id, x1, y1, [[0, 0], [x2-x1, y2-y1]], color=color, sw=sw, dash=dash)

elements = []

# ─── TITLE ───────────────────────────────────────────────────────────────────
elements.append(text("title", 0, 12, 1800, 36,
    "TSG 360 EMI — Data Flow Diagram  |  Two Primary Flows", 24, "#1e1e1e"))

# ─── SECTION LABELS ──────────────────────────────────────────────────────────
elements.append(text("sec1", 195, 40, 750, 24,
    "◀  TRANSACTION LIFECYCLE FLOW  ▶", 13, "#7048e8", "center"))
elements.append(text("sec2", 965, 40, 820, 24,
    "◀  MERCHANT ONBOARDING LIFECYCLE FLOW  ▶", 13, "#2f9e44", "center"))

# ─── SWIMLANE DEFINITIONS ────────────────────────────────────────────────────
lanes = [
    # (label, y, h, bg, header_color, stroke)
    ("Merchant /\nCustomer",        65,  110, "#e7f5ff", "#1971c2", "#1971c2"),
    ("External\nProviders",         175, 110, "#fff3bf", "#e67700", "#e67700"),
    ("360 EMI\nPlatform",           285, 170, "#e5dbff", "#7048e8", "#7048e8"),
    ("Data\nLayer",                 455, 110, "#ebfbee", "#2f9e44", "#2f9e44"),
    ("Compliance\nTeam & FCA",      565, 120, "#ffe3e3", "#c92a2a", "#c92a2a"),
]

lane_y = {}     # lane_index -> top y
lane_cy = {}    # lane_index -> center y

for i, (lbl, y, h, bg, hc, sc) in enumerate(lanes):
    lane_y[i] = y
    lane_cy[i] = y + h // 2

    # Background stripe (full width)
    elements.append(rect(f"bg_{i}", 0, y, 1800, h, sc, bg, sw=1, rough=0))
    # Header box
    elements.append(rect(f"hdr_{i}", 0, y, 190, h, sc, hc, sw=2, rough=0))
    # Header text (white)
    elements.append(text(f"hdrt_{i}", 5, y, 180, h, lbl, 13, "#ffffff", "center"))

# ─── VERTICAL DIVIDER ────────────────────────────────────────────────────────
elements.append(line("div", 965, 65, 965, 685, "#868e96", 2, "dashed"))

# ─── HELPER: Box + label ─────────────────────────────────────────────────────
BW, BH = 155, 58

def add_box(eid, label, lane_i, bx, stroke, bg):
    by = lane_cy[lane_i] - BH // 2
    elements.append(rect(eid + "_r", bx, by, BW, BH, stroke, bg, sw=2, rough=1))
    elements.append(text(eid + "_t", bx + 4, by + 2, BW - 8, BH - 4, label, 12, stroke, "center"))
    return (bx + BW // 2, lane_cy[lane_i])  # center (cx, cy)

# ─── TRANSACTION FLOW BOXES ──────────────────────────────────────────────────
t1 = add_box("t1", "Payment Transaction\nReceived", 1, 210, "#e67700", "#fff9db")
t2 = add_box("t2", "Scheme Adapter\n(Visa/MC/FPS/SEPA)", 2, 375, "#7048e8", "#f3f0ff")
t3 = add_box("t3", "Event Published\nto Kafka", 3, 375, "#2f9e44", "#d3f9d8")
t4 = add_box("t4", "Reconciliation\nAI Engine", 2, 545, "#7048e8", "#f3f0ff")
t5 = add_box("t5", "Safeguarding\nBreach Predictor", 2, 715, "#c92a2a", "#ffe3e3")
t6 = add_box("t6", "FCA Report\nGenerated & Filed", 4, 715, "#c92a2a", "#ffe3e3")

# Transaction arrows
def arr(eid, cx1, cy1, cx2, cy2, color="#7048e8", dash="solid"):
    elements.append(arrow(eid, cx1, cy1, [[0,0],[cx2-cx1, cy2-cy1]], color, 2, dash))

arr("at12", t1[0], t1[1]+28, t2[0], t2[1]-29, "#e67700")         # T1→T2 (down)
arr("at23", t2[0], t2[1]+29, t3[0], t3[1]-28, "#7048e8")          # T2→T3 (down to data)
arr("at34", t3[0]+78, t3[1], t4[0]-78, t4[1], "#2f9e44", "dashed") # T3→T4 (data back up via event)
arr("at45", t4[0]+78, t4[1], t5[0]-78, t5[1], "#7048e8")           # T4→T5
arr("at56", t5[0], t5[1]+29, t6[0], t6[1]-28, "#c92a2a")           # T5→T6 (down to FCA)

# Arrow labels
elements.append(text("al12", (t1[0]+t2[0])//2+5, (t1[1]+t2[1])//2-10, 130, 20, "transaction data", 10, "#e67700"))
elements.append(text("al23", t2[0]+10, (t2[1]+t3[1])//2, 130, 20, "publish event", 10, "#7048e8"))
elements.append(text("al34", (t3[0]+t4[0])//2, t3[1]-15, 120, 18, "consume event", 10, "#2f9e44"))
elements.append(text("al45", (t4[0]+t5[0])//2, t4[1]-18, 130, 18, "reconciled data", 10, "#7048e8"))
elements.append(text("al56", t5[0]+10, (t5[1]+t6[1])//2, 120, 18, "compliance output", 10, "#c92a2a"))

# ─── ONBOARDING FLOW BOXES ───────────────────────────────────────────────────
o1 = add_box("o1", "Merchant\nApplies", 0, 1010, "#1971c2", "#dbe4ff")
o2 = add_box("o2", "KYC / AML\nProvider (3rd Party)", 1, 1190, "#e67700", "#fff9db")
o3 = add_box("o3", "KYC/KYB Engine\n(AI Processing)", 2, 1190, "#7048e8", "#f3f0ff")
o4 = add_box("o4", "Merchant Risk\nAnalyser (AI)", 2, 1380, "#7048e8", "#f3f0ff")
o5 = add_box("o5", "Risk Score\nStored (PostgreSQL)", 3, 1380, "#2f9e44", "#d3f9d8")
o6 = add_box("o6", "Onboarding\nApproved / Referred", 0, 1570, "#1971c2", "#dbe4ff")
o7 = add_box("o7", "Governance Hub\nRecorded", 4, 1570, "#c92a2a", "#ffe3e3")

# Onboarding arrows
arr("ao12", o1[0], o1[1]+28, o2[0], o2[1]-29, "#1971c2")          # O1→O2
arr("ao23", o2[0], o2[1]+29, o3[0], o3[1]-29, "#e67700")          # O2→O3
arr("ao34", o3[0]+78, o3[1], o4[0]-78, o4[1], "#7048e8")           # O3→O4
arr("ao45", o4[0], o4[1]+29, o5[0], o5[1]-28, "#7048e8")           # O4→O5
arr("ao46", o4[0]+78, o4[1], o6[0]-78, o6[1], "#1971c2", "dashed") # O4→O6 (approval)
arr("ao47", o4[0], o4[1]+29, o7[0], o7[1]-28, "#c92a2a", "dashed") # O4→O7 (governance)

elements.append(text("aol12", (o1[0]+o2[0])//2+5, (o1[1]+o2[1])//2-10, 130, 18, "submit docs", 10, "#1971c2"))
elements.append(text("aol23", o2[0]+10, (o2[1]+o3[1])//2, 110, 18, "verify identity", 10, "#e67700"))
elements.append(text("aol34", (o3[0]+o4[0])//2, o3[1]-18, 130, 18, "score request", 10, "#7048e8"))
elements.append(text("aol45", o4[0]+10, (o4[1]+o5[1])//2, 110, 18, "persist score", 10, "#7048e8"))
elements.append(text("aol46", (o4[0]+o6[0])//2, o4[1]-18, 130, 18, "decision", 10, "#1971c2"))
elements.append(text("aol47", o7[0]-70, (o4[1]+o7[1])//2, 110, 18, "record", 10, "#c92a2a"))

# ─── LEGEND ──────────────────────────────────────────────────────────────────
elements.append(rect("leg_box", 200, 700, 560, 50, "#adb5bd", "#f8f9fa", 1, 0))
elements.append(text("leg_txt", 210, 700, 540, 50,
    "—— Solid arrows: primary data flow   ·   - - Dashed arrows: derived / async flow", 11, "#495057"))

# ─── COMPILE ─────────────────────────────────────────────────────────────────
diagram = {
    "type": "excalidraw",
    "version": 2,
    "source": "https://excalidraw.com",
    "elements": elements,
    "appState": {"viewBackgroundColor": "#ffffff", "gridSize": 20},
    "files": {}
}

out_path = r"C:\Sudeep\SEQATO Projects\TSG 360 EMI\docs\diagrams\diagram3-data-flow.excalidraw"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(diagram, f, indent=2)

print(f"Created: {out_path}")
print(f"Total elements: {len(elements)}")
