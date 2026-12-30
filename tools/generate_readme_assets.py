#!/usr/bin/env python3
"""Generate every README SVG asset for Stress-Predict-Dataset-by-Ayano.

One visual system: deep navy / teal / blue / violet / warm white.
System font stack only. CSS keyframe animation inside the SVG only
(GitHub renders README images as images: no JS, no hover).
Entrance states stay visible so static renderers show the final card.

Usage:  python3 tools/generate_readme_assets.py
Writes: docs/assets/{branding,diagrams,charts,decorations}/*.svg
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
NAVY, TEAL, BLUE, VIOLET, WARM = "#07111F", "#2DD4BF", "#60A5FA", "#A78BFA", "#FAF6EF"
FONT = "-apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

DARK = dict(bg=NAVY, card="#0C1B30", card2="#0A1626", ink=WARM, muted="#9FB3C8",
            line="#1E3A5C", teal=TEAL, blue=BLUE, violet=VIOLET, chip="#0E2238")
LIGHT = dict(bg=WARM, card="#FFFFFF", card2="#F3EDE0", ink=NAVY, muted="#4A5A6E",
             line="#D8CFBB", teal="#0D9488", blue="#2563EB", violet="#7C3AED", chip="#EAF6F3")

STYLE = """
  .fade { animation: fadeUp 1.1s ease-out both; }
  .d1 { animation-delay: .12s; } .d2 { animation-delay: .24s; } .d3 { animation-delay: .36s; }
  @keyframes fadeUp { from { opacity: .25; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
  .pulse { stroke-dasharray: 620; stroke-dashoffset: 0; animation: draw 4.5s ease-in-out infinite; }
  @keyframes draw { 0% { stroke-dashoffset: 620; } 55% { stroke-dashoffset: 0; } 100% { stroke-dashoffset: -620; } }
  .float { animation: floaty 5s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }
  .float2 { animation: floaty 6.5s ease-in-out infinite alternate-reverse; transform-box: fill-box; transform-origin: center; }
  @keyframes floaty { from { transform: translateY(-5px); } to { transform: translateY(6px); } }
  .twinkle { animation: tw 3.2s ease-in-out infinite alternate; }
  @keyframes tw { from { opacity: .35; } to { opacity: 1; } }
  .flow { stroke-dasharray: 7 7; animation: dash 1.6s linear infinite; }
  @keyframes dash { to { stroke-dashoffset: -28; } }
  @media (prefers-reduced-motion: reduce) { * { animation: none !important; } .pulse { stroke-dashoffset: 0; } }
"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(title)}">\n<title>{escape(title)}</title>\n'
            f'<style>{STYLE}</style>\n{body}\n</svg>\n')


def t(x, y, s, size=24, fill=WARM, weight=600, anchor="start", family=FONT, spacing=None, cls=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{sp}{c}>{escape(s)}</text>')


def card(x, y, w, h, th, r=22, fill=None):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or th["card"]}" '
            f'stroke="{th["line"]}" stroke-width="1.5"/>')


def chip(x, y, label, th, color):
    w = 26 + len(label) * 13
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="40" rx="20" fill="{th["chip"]}" '
            f'stroke="{color}" stroke-width="1.5"/>'
            + t(x + w / 2, y + 27, label, 19, color, 700, "middle", MONO) + "</g>"), w


def ecg(x, y, scale=1.0, color=TEAL, cls="pulse", width=4):
    pts = [(0, 30), (55, 30), (72, 8), (92, 52), (108, 30), (150, 30), (168, -28),
           (188, 66), (206, 30), (262, 30), (280, 12), (298, 46), (314, 30), (380, 30)]
    d = "M" + " L".join(f"{x + px * scale:.0f} {y + py * scale:.0f}" for px, py in pts)
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round" class="{cls}"/>')


def dots(x, y, cols, rows, th, gap=26, r=4):
    out = []
    colors = [th["teal"], th["blue"], th["violet"]]
    for i in range(cols):
        for j in range(rows):
            if (i * 7 + j * 3) % 5 == 0:
                continue
            cls = ' class="twinkle"' if (i + j) % 4 == 0 else ""
            out.append(f'<circle cx="{x + i * gap}" cy="{y + j * gap}" r="{r}" '
                       f'fill="{colors[(i + j) % 3]}" opacity="0.55"{cls}/>')
    return "".join(out)


def arrow(x1, y1, x2, y2, th, color=None):
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color or th["teal"]}" stroke-width="3" '
            f'fill="none" class="flow" marker-end="url(#arr)"/>')


def defs(th):
    return f'''<defs>
<linearGradient id="grad" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{th["teal"]}"><animate attributeName="stop-color" values="{th["teal"]};{th["blue"]};{th["teal"]}" dur="9s" repeatCount="indefinite"/></stop>
<stop offset="0.55" stop-color="{th["blue"]}"><animate attributeName="stop-color" values="{th["blue"]};{th["violet"]};{th["blue"]}" dur="9s" repeatCount="indefinite"/></stop>
<stop offset="1" stop-color="{th["violet"]}"><animate attributeName="stop-color" values="{th["violet"]};{th["teal"]};{th["violet"]}" dur="9s" repeatCount="indefinite"/></stop>
</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="{th["teal"]}" stop-opacity="0.30"/>
<stop offset="1" stop-color="{th["teal"]}" stop-opacity="0"/>
</radialGradient>
<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0 0 L10 5 L0 10 z" fill="{th["teal"]}"/></marker>
</defs>'''


# ---------------------------------------------------------------- hero
def hero(th, dark=True):
    b = [defs(th)]
    b.append(f'<rect width="1600" height="560" rx="28" fill="{th["bg"]}"/>')
    b.append(f'<circle cx="1290" cy="250" r="330" fill="url(#glow)"/>')
    b.append(dots(1120, 56, 14, 4, th))
    # synthetic badge
    b.append(f'<g class="fade"><rect x="80" y="62" width="560" height="46" rx="23" fill="{th["chip"]}" stroke="{th["violet"]}" stroke-width="2"/>'
             f'<circle cx="112" cy="85" r="8" fill="{th["violet"]}" class="twinkle"/>'
             + t(134, 94, "SYNTHETIC DATA · EDUCATIONAL ONLY", 21, th["violet"], 800, spacing=1.5) + "</g>")
    b.append(t(80, 196, "Stress-Predict Dataset", 84, th["ink"], 850, cls="fade d1"))
    b.append(f'<text x="80" y="282" font-family="{FONT}" font-size="84" font-weight="850" fill="url(#grad)" class="fade d2">by Ayano</text>')
    b.append(t(80, 340, "A 600-participant synthetic wearable dataset, a research notebook,", 28, th["muted"], 500, cls="fade d2"))
    b.append(t(80, 380, "and a local-first assessment app — built to learn, not to diagnose.", 28, th["muted"], 500, cls="fade d2"))
    x = 80
    for label, color in [("HR", th["teal"]), ("RR", th["blue"]), ("EDA", th["violet"]),
                         ("TEMP", th["teal"]), ("PSS", th["blue"]), ("STAI", th["violet"])]:
        c, w = chip(x, 420, label, th, color)
        b.append(c)
        x += w + 16
    b.append(t(80, 516, "Muhammad Ayan Ali  ·  @Ayyano  ·  600 synthetic  ·  17 columns",
               22, th["muted"], 600, family=MONO))
    # wearable watch illustration
    b.append(f'''<g class="float">
<rect x="1246" y="96" width="96" height="120" rx="34" fill="{th["card2"]}" stroke="{th["line"]}" stroke-width="2"/>
<rect x="1246" y="392" width="96" height="120" rx="34" fill="{th["card2"]}" stroke="{th["line"]}" stroke-width="2"/>
<rect x="1186" y="196" width="216" height="216" rx="58" fill="{th["card"]}" stroke="url(#grad)" stroke-width="4"/>
<circle cx="1294" cy="272" r="52" fill="none" stroke="{th["line"]}" stroke-width="3"/>
</g>''')
    b.append(ecg(1216, 256, 0.42, th["teal"], width=5))
    b.append(t(1294, 368, "synthetic", 22, th["muted"], 700, "middle", MONO))
    # cohort squares
    sq = []
    for i in range(8):
        for j in range(3):
            color = [th["teal"], th["blue"], th["violet"]][(i + j) % 3]
            sq.append(f'<rect x="{1080 + i * 30}" y="{452 + j * 30}" width="20" height="20" rx="5" fill="{color}" opacity="{0.35 + ((i * 3 + j) % 4) * 0.18:.2f}"/>')
    b.append(f'<g class="float2">{"".join(sq)}</g>')
    b.append(t(1080, 436, "6 cohorts × 100", 20, th["muted"], 700, family=MONO))
    return svg(1600, 560, "".join(b),
               "Stress-Predict Dataset by Ayano — synthetic educational dataset, not clinical data")


# ---------------------------------------------------------------- diagrams
def box(x, y, w, h, title, lines, th, accent):
    out = [card(x, y, w, h, th),
           f'<rect x="{x}" y="{y}" width="8" height="{h}" rx="4" fill="{accent}"/>',
           t(x + 28, y + 42, title, 25, th["ink"], 800)]
    for i, line in enumerate(lines):
        out.append(t(x + 28, y + 78 + i * 30, line, 20, th["muted"], 500))
    return "".join(out)


def architecture():
    th = DARK
    b = [defs(th), f'<rect width="1200" height="780" rx="24" fill="{th["bg"]}"/>']
    b.append(t(56, 64, "System architecture", 38, th["ink"], 850))
    b.append(t(56, 100, "Three distinct deliverables — notebook, synthetic data, packaged app", 22, th["muted"], 500))
    b.append(t(56, 152, "RESEARCH NOTEBOOK  ·  finally.ipynb", 20, th["teal"], 800, family=MONO, spacing=1.5))
    b.append(box(56, 172, 330, 150, "Synthetic CSV", ["600 rows · 17 columns", "or generated fallback"], th, th["teal"]))
    b.append(box(436, 172, 330, 150, "Feature engineering", ["baseline-relative HR / RR", "missing values · outliers"], th, th["blue"]))
    b.append(box(816, 172, 330, 150, "Model comparison", ["scikit-learn · XGBoost", "LightGBM · stratified CV"], th, th["violet"]))
    b.append(arrow(392, 247, 428, 247, th)); b.append(arrow(772, 247, 808, 247, th))
    b.append(box(436, 352, 330, 130, "Plots + PDF reports", ["Matplotlib · Seaborn", "Plotly · ReportLab"], th, th["blue"]))
    b.append(box(816, 352, 330, 130, "Dash dashboard cell", ["optional Ollama (mistral)", "tunnel warning — see README"], th, th["violet"]))
    b.append(arrow(980, 328, 980, 344, th)); b.append(arrow(600, 328, 600, 344, th))
    b.append(t(56, 540, "PACKAGED APP  ·  NeuroPulse_AI_Pathology_Pro_v9.zip  (source inside the ZIP)", 20, th["blue"], 800, family=MONO, spacing=1.5))
    b.append(box(56, 560, 330, 160, "Static frontend", ["HTML / CSS / vanilla JS", "14-step assessment"], th, th["teal"]))
    b.append(box(436, 560, 330, 160, "FastAPI backend", ["inference · PDF reports", "127.0.0.1:8765"], th, th["blue"]))
    b.append(box(816, 560, 330, 160, "SQLite + Electron", ["local records, unencrypted", "optional desktop shell"], th, th["violet"]))
    b.append(arrow(392, 640, 428, 640, th)); b.append(arrow(772, 640, 808, 640, th))
    return svg(1200, 780, "".join(b), "Architecture: notebook pipeline and packaged FastAPI app")


def data_flow():
    th = DARK
    b = [defs(th), f'<rect width="1200" height="660" rx="24" fill="{th["bg"]}"/>']
    b.append(t(56, 64, "Data flow", 38, th["ink"], 850))
    b.append(t(56, 100, "Synthetic signals in, educational outputs out — nothing leaves the machine by default", 22, th["muted"], 500))
    b.append(t(56, 154, "NOTEBOOK FLOW", 20, th["teal"], 800, family=MONO, spacing=1.5))
    steps = [("Signals", "HR/RR/EDA/TEMP"), ("Questionnaires", "PSS · STAI"),
             ("Baseline deltas", "task − resting"), ("Classifiers", "stratified CV"),
             ("Reports", "plots · PDFs")]
    x = 56
    for i, (title, sub) in enumerate(steps):
        w = 196
        b.append(box(x, 176, w, 140, title, [sub], th, [th["teal"], th["blue"], th["violet"]][i % 3]))
        if i < 4:
            b.append(arrow(x + w + 6, 246, x + w + 22, 246, th))
        x += w + 28
    b.append(t(56, 396, "APP FLOW", 20, th["blue"], 800, family=MONO, spacing=1.5))
    steps2 = [("Assessment", "14 guided steps"), ("FastAPI API", "/api/analyze"),
              ("Model engine", "full + wearable"), ("SQLite", "local records"),
              ("PDF report", "/api/report/pdf")]
    x = 56
    for i, (title, sub) in enumerate(steps2):
        w = 196
        b.append(box(x, 418, w, 140, title, [sub], th, [th["blue"], th["violet"], th["teal"]][i % 3]))
        if i < 4:
            b.append(arrow(x + w + 6, 488, x + w + 22, 488, th))
        x += w + 28
    b.append(t(56, 618, "⚠  Synthetic data only — outputs are not medical diagnoses.", 22, th["violet"], 700))
    return svg(1200, 660, "".join(b), "Data flow for the notebook and the packaged app")


def schema():
    th = DARK
    groups = [
        ("Identity", th["teal"], ["Participant_ID", "Assigned Name"]),
        ("Questionnaires", th["blue"], ["Age · Gender", "PSS", "STAI-State", "STAI-Trait"]),
        ("Cardiac (HR)", th["violet"], ["HR (resting)", "Stroop HR", "Interview HR", "Hyperventilation HR"]),
        ("Respiration (RR)", th["teal"], ["RR (resting)", "Stress Resp Rate"]),
        ("EDA + thermal", th["blue"], ["Mean EDA", "Skin Temp"]),
        ("Label + time", th["violet"], ["Label (0 / 1)", "Time"]),
    ]
    b = [defs(th), f'<rect width="1200" height="720" rx="24" fill="{th["bg"]}"/>']
    b.append(t(56, 64, "Dataset schema — 17 columns", 38, th["ink"], 850))
    b.append(t(56, 100, "synthetic_stress_predict_600_participants.csv · 600 synthetic rows", 22, th["muted"], 500, family=MONO))
    for i, (title, accent, cols) in enumerate(groups):
        x = 56 + (i % 3) * 376
        y = 140 + (i // 3) * 237
        b.append(box(x, y, 348, 205, title, cols, th, accent))
    return svg(1200, 640, "".join(b), "The 17 dataset columns grouped by meaning")


def composition():
    th = DARK
    b = [defs(th), f'<rect width="1200" height="580" rx="24" fill="{th["bg"]}"/>']
    b.append(t(56, 64, "Dataset composition", 38, th["ink"], 850))
    b.append(t(56, 100, "Verified counts only — synthetic, class-balanced by construction", 22, th["muted"], 500))
    # donut 300/300
    import math
    cx, cy, r = 250, 330, 130
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{th["blue"]}" stroke-width="52"/>')
    b.append(f'<path d="M{cx} {cy - r} A{r} {r} 0 0 1 {cx} {cy + r}" fill="none" stroke="{th["teal"]}" stroke-width="52"/>')
    b.append(t(cx, cy - 4, "600", 56, th["ink"], 850, "middle"))
    b.append(t(cx, cy + 36, "synthetic rows", 21, th["muted"], 600, "middle"))
    b.append(f'<rect x="150" y="500" width="22" height="22" rx="6" fill="{th["teal"]}"/>')
    b.append(t(184, 518, "Label 0 — 300", 22, th["ink"], 700))
    b.append(f'<rect x="380" y="500" width="22" height="22" rx="6" fill="{th["blue"]}"/>')
    b.append(t(414, 518, "Label 1 — 300", 22, th["ink"], 700))
    # cohort bars
    b.append(t(640, 176, "6 demographic cohorts × 100 rows", 24, th["ink"], 800))
    for i in range(6):
        y = 210 + i * 52
        color = [th["teal"], th["blue"], th["violet"]][i % 3]
        b.append(t(640, y + 26, f"C{i + 1}", 21, th["muted"], 700, family=MONO))
        b.append(f'<rect x="700" y="{y}" width="360" height="34" rx="10" fill="{th["card2"]}" stroke="{th["line"]}"/>')
        b.append(f'<rect x="700" y="{y}" width="360" height="34" rx="10" fill="{color}" opacity="0.85">'
                 f'<animate attributeName="width" values="0;360" dur="1.4s" begin="{i * 0.12}s" fill="freeze"/></rect>')
        b.append(t(1076, y + 26, "100", 21, th["ink"], 700, family=MONO))
    b.append(t(640, 548, "17 columns · 2 labels · 0 real people", 20, th["violet"], 800, family=MONO))
    return svg(1200, 580, "".join(b), "Dataset composition: 600 rows, 300 per label, 6 cohorts of 100")


def divider():
    th = DARK
    b = [defs(th), f'<rect width="1200" height="84" fill="none"/>']
    b.append(f'<line x1="40" y1="42" x2="430" y2="42" stroke="{th["line"]}" stroke-width="2"/>')
    b.append(ecg(440, 14, 0.85, th["teal"], width=3.5))
    b.append(f'<line x1="780" y1="42" x2="1160" y2="42" stroke="{th["line"]}" stroke-width="2"/>')
    return svg(1200, 84, "".join(b), "Animated ECG divider")


def footer():
    th = DARK
    b = [defs(th), f'<rect width="1200" height="230" rx="24" fill="{th["bg"]}"/>']
    b.append(dots(920, 40, 8, 3, th))
    b.append(ecg(56, 52, 0.9, th["teal"], width=4))
    b.append(t(56, 168, "Built to learn — synthetic data, honest labels.", 30, th["ink"], 800))
    b.append(t(56, 204, "Muhammad Ayan Ali · @Ayyano · educational / prototyping only · not a medical device",
               21, th["muted"], 600, family=MONO))
    return svg(1200, 230, "".join(b), "Footer: built to learn, synthetic data, honest labels")


FILES = {
    "docs/assets/branding/hero-dark.svg": lambda: hero(DARK, True),
    "docs/assets/branding/hero-light.svg": lambda: hero(LIGHT, False),
    "docs/assets/diagrams/architecture.svg": architecture,
    "docs/assets/diagrams/data-flow.svg": data_flow,
    "docs/assets/diagrams/dataset-schema.svg": schema,
    "docs/assets/charts/dataset-composition.svg": composition,
    "docs/assets/decorations/divider.svg": divider,
    "docs/assets/decorations/footer.svg": footer,
}

if __name__ == "__main__":
    for rel, fn in FILES.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(fn(), encoding="utf-8")
        print(f"wrote {rel} ({path.stat().st_size} bytes)")
