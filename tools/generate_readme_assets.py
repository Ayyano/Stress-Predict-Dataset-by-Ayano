#!/usr/bin/env python3
"""Generate astonishing illustrated README assets for Stress-Predict Dataset by Ayano.
Synthetic educational dataset only. Verified numbers only: 600 rows, 300/300 labels,
6 cohorts x 100, 17 columns, 0 real people. No clinical or real-data claims.
Run: python3 tools/generate_readme_assets.py
"""
import math, os, random

ROOT = os.path.join(os.path.dirname(__file__), "..")
FONT = "-apple-system,'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',Consolas,Menlo,monospace"
TEAL, BLUE, VIOLET, PINK, AMBER = "#2DD4BF", "#60A5FA", "#A78BFA", "#F472B6", "#FBBF24"
INK, MUT, FAINT = "#FAF6EF", "#A9BCD6", "#7E93B4"
random.seed(42)

CSS = """
<style>
.fade{animation:fadeUp 1s cubic-bezier(.2,.8,.3,1) both}
.d1{animation-delay:.1s}.d2{animation-delay:.22s}.d3{animation-delay:.34s}.d4{animation-delay:.46s}.d5{animation-delay:.58s}
@keyframes fadeUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
.float{animation:floaty 5s ease-in-out infinite}
.float2{animation:floaty 6.5s ease-in-out infinite reverse}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
.ecg{stroke-dasharray:900;stroke-dashoffset:0;animation:ecgdraw 4.5s linear infinite}
@keyframes ecgdraw{0%{stroke-dashoffset:900}55%{stroke-dashoffset:0}100%{stroke-dashoffset:-900}}
.flow{stroke-dasharray:7 9;animation:dashmove 1.4s linear infinite}
@keyframes dashmove{to{stroke-dashoffset:-32}}
.pulse{animation:pulse 2.2s ease-in-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes pulse{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.35);opacity:.65}}
.twinkle{animation:tw 3s ease-in-out infinite}
.tw2{animation:tw 3.8s ease-in-out infinite reverse}
@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}
.shimmer{animation:shim 5s ease-in-out infinite}
@keyframes shim{0%,100%{opacity:.55}50%{opacity:1}}
.spin-slow{animation:spin 26s linear infinite;transform-origin:center;transform-box:fill-box}
@keyframes spin{to{transform:rotate(360deg)}}
.blink{animation:blink 1.1s steps(1) infinite}
@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:0}}
.needle{animation:needle 3.6s ease-in-out infinite alternate}
@keyframes needle{from{transform:rotate(-16deg)}to{transform:rotate(15deg)}}
.breathe{animation:breathe 4s ease-in-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes breathe{0%,100%{transform:scale(.82);opacity:.75}50%{transform:scale(1.12);opacity:1}}
.typebar{animation:typebar 5s steps(28) infinite}
@keyframes typebar{0%{transform:scaleX(0)}70%,100%{transform:scaleX(1)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

def defs(light=False):
    bg = ("#FFF9EF", "#EAF4FF", "#F1EAFE") if light else ("#050D1C", "#0A1B33", "#1B1040")
    card = ("#FFFFFF", "#F2F7FF") if light else ("#12263F", "#0C1A2E")
    return f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{bg[0]}"/><stop offset=".55" stop-color="{bg[1]}"/><stop offset="1" stop-color="{bg[2]}"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{card[0]}"/><stop offset="1" stop-color="{card[1]}"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#FFFFFF" stop-opacity="{'.55' if light else '.14'}"/>
<stop offset="1" stop-color="#FFFFFF" stop-opacity="{'.18' if light else '.04'}"/></linearGradient>
<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{TEAL}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
<linearGradient id="tealG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5EEAD4"/><stop offset="1" stop-color="#0D9488"/></linearGradient>
<linearGradient id="blueG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#93C5FD"/><stop offset="1" stop-color="#2563EB"/></linearGradient>
<linearGradient id="vioG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C4B5FD"/><stop offset="1" stop-color="#7C3AED"/></linearGradient>
<linearGradient id="pinkG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F9A8D4"/><stop offset="1" stop-color="#DB2777"/></linearGradient>
<radialGradient id="glowT"><stop offset="0" stop-color="{TEAL}" stop-opacity=".5"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowV"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".45"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB"><stop offset="0" stop-color="{BLUE}" stop-opacity=".4"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
<filter id="shadow" x="-30%" y="-30%" width="160%" height="170%">
<feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#01040C" flood-opacity=".45"/></filter>
<filter id="soft" x="-30%" y="-30%" width="160%" height="170%">
<feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#01040C" flood-opacity=".35"/></filter>
</defs>"""

def svg(w, h, label, body, light=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{label}"><title>{label}</title>{CSS}{defs(light)}{body}</svg>')

def bg(w, h, light=False, avoid=None):
    # particles masked out of text zones (headings / hero left column)
    zones = avoid if avoid is not None else [(0, 0, w*0.82, 196)]
    dots = ""
    placed = 0; tries = 0
    while placed < 40 and tries < 400:
        tries += 1
        x, y = random.uniform(24, w-24), random.uniform(20, h-20)
        if any(zx-14 < x < zx+zw+14 and zy-14 < y < zy+zh+14 for zx, zy, zw, zh in zones):
            continue
        c = random.choice([TEAL, BLUE, VIOLET])
        cls = "twinkle" if placed % 2 else "tw2"
        dots += f'<circle class="{cls}" cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1.4,3.0):.1f}" fill="{c}"/>'
        placed += 1
    mesh = (f'<circle cx="{w*0.72:.0f}" cy="{h*0.18:.0f}" r="{h*0.34:.0f}" fill="url(#glowB)"/>'
            f'<circle cx="{w*0.2:.0f}" cy="{h*0.78:.0f}" r="{h*0.3:.0f}" fill="url(#glowT)"/>'
            f'<polygon points="{w*0.45:.0f},0 {w:.0f},0 {w:.0f},{h*0.32:.0f} {w*0.72:.0f},0" fill="#FFFFFF" opacity="0.018"/>')
    return (f'<rect width="{w}" height="{h}" rx="30" fill="url(#bg)"/>'
            f'<circle cx="{w*0.88:.0f}" cy="{h*0.08:.0f}" r="{h*0.62:.0f}" fill="url(#glowT)"/>'
            f'<circle cx="{w*0.06:.0f}" cy="{h*0.96:.0f}" r="{h*0.55:.0f}" fill="url(#glowV)"/>'
            f'<circle cx="{w*0.5:.0f}" cy="{h*1.05:.0f}" r="{h*0.5:.0f}" fill="url(#glowB)"/>{mesh}{dots}')

def T(x, y, s, size=16, fill=INK, weight=600, anchor="start", mono=False, ls=None, opacity=None):
    s = str(s).replace("&", "&amp;")
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    l = f' letter-spacing="{ls}"' if ls else ""
    o = f' opacity="{opacity}"' if opacity else ""
    fam = MONO if mono else FONT
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}"{a}{l}{o}>{s}</text>')

def card(x, y, w, h, accent=TEAL, r=20, cls=""):
    return (f'<g class="{cls}" filter="url(#soft)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="url(#card)" stroke="{accent}" stroke-opacity=".45" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#glass)"/>'
            f'<rect x="{x+16}" y="{y}" width="{min(72,w-32)}" height="5" rx="2.5" fill="{accent}"/>'
            f'<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h-4}" rx="{r-2}" fill="none" stroke="#FFFFFF" stroke-opacity=".09"/>'
            f'</g>')

DARK_TEXT = {TEAL: "#0F766E", BLUE: "#2563EB", VIOLET: "#7C3AED", PINK: "#DB2777", AMBER: "#B45309"}
def chip(x, y, label, color, w=None, light=False):
    w = w or (len(label)*10 + 30)
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="34" rx="17" fill="{color}" fill-opacity=".2" '
            f'stroke="{color}" stroke-opacity=".75" stroke-width="1.5"/>'
            f'{T(x+w/2, y+22, label, 14.5, DARK_TEXT.get(color, color) if light else color, 800, "middle", mono=True)}</g>')

def badge_num(x, y, n, color):
    return (f'<g filter="url(#soft)"><circle cx="{x}" cy="{y}" r="17" fill="{color}"/>'
            f'{T(x, y+6, str(n), 16, "#07111F", 900, "middle")}</g>')

def spark(x, y, w, h, color, seed=1, fill_area=True):
    rnd = random.Random(seed)
    pts, v = [], 0.55
    for i in range(9):
        v = max(.12, min(.9, v + rnd.uniform(-.3, .34)))
        pts.append((x + w*i/8, y + h*(1-v)))
    line = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    area = f'<polygon points="{x},{y+h} {line} {x+w},{y+h}" fill="{color}" opacity=".16"/>' if fill_area else ""
    dots = "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="3" fill="{color}"/>' for a, b in pts[::4])
    return f'{area}<polyline points="{line}" fill="none" stroke="{color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>{dots}'

def ecg_path(x, y, w, amp=26):
    u = w/10
    return (f"M{x} {y} h{u*1.6:.0f} l{u*.45:.0f} {-amp*.45:.0f} l{u*.5:.0f} {amp:.0f} "
            f"l{u*.55:.0f} {-amp*1.5:.0f} l{u*.5:.0f} {amp*1.35:.0f} l{u*.45:.0f} {-amp*.35:.0f} "
            f"h{u*1.7:.0f} l{u*.45:.0f} {-amp*.45:.0f} l{u*.5:.0f} {amp:.0f} l{u*.55:.0f} {-amp*1.5:.0f} "
            f"l{u*.5:.0f} {amp*1.35:.0f} l{u*.45:.0f} {-amp*.35:.0f} h{u*1.05:.0f}")

def wrist_watch(wx, wy, s=1.0, angle=-32):
    """Watch strapped on a raised wrist: strap wraps forearm, face shows ECG + demo readout."""
    return f'''<g transform="rotate({angle} {wx} {wy})" filter="url(#soft)">
<rect x="{wx-13*s}" y="{wy-34*s}" width="{26*s}" height="{68*s}" rx="{11*s}" fill="#0F2A44"/>
<rect x="{wx-13*s}" y="{wy-34*s}" width="{26*s}" height="{68*s}" rx="{11*s}" fill="none" stroke="{TEAL}" stroke-opacity=".55" stroke-width="{1.6*s}"/>
<circle cx="{wx}" cy="{wy-26*s}" r="{2.2*s}" fill="{TEAL}"/><circle cx="{wx}" cy="{wy+26*s}" r="{2.2*s}" fill="{TEAL}"/>
<rect x="{wx+24*s}" y="{wy-7*s}" width="{6*s}" height="{14*s}" rx="{3*s}" fill="{VIOLET}"/>
<rect x="{wx-27*s}" y="{wy-31*s}" width="{54*s}" height="{62*s}" rx="{17*s}" fill="#07182B" stroke="url(#accent)" stroke-width="{3*s}"/>
<path class="ecg" d="{ecg_path(wx-19*s, wy-11*s, 38*s, 9*s)}" fill="none" stroke="{TEAL}" stroke-width="{2.6*s}" stroke-linecap="round"/>
{T(wx, wy+13*s, "74", 15*s, INK, 900, "middle", mono=True)}
{T(wx, wy+25*s, "bpm demo", 7.5*s, MUT, 700, "middle", mono=True)}</g>'''

def person(cx, cy, s=1.0, skin="#F2C49B", hoodie="url(#blueG)", pants="#22385C", with_watch=True):
    """Polished illustrated character: hair, hoodie, raised wrist with strapped watch. cy=head centre."""
    sh = f'<ellipse cx="{cx+6*s}" cy="{cy+208*s}" rx="{62*s}" ry="{11*s}" fill="#01040C" opacity=".38"/>'
    legs = f'''<path d="M{cx-30*s} {cy+112*s} h{27*s} l{3*s} {74*s} h{-27*s} Z" fill="{pants}"/>
<path d="M{cx+4*s} {cy+112*s} h{27*s} l{6*s} {74*s} h{-27*s} Z" fill="{pants}" opacity=".92"/>
<rect x="{cx-28*s}" y="{cy+176*s}" width="{27*s}" height="{10*s}" rx="{4*s}" fill="#314E77"/>
<rect x="{cx+9*s}" y="{cy+176*s}" width="{27*s}" height="{10*s}" rx="{4*s}" fill="#314E77"/>
<g><path d="M{cx-34*s} {cy+186*s} q{-4*s} {13*s} {10*s} {13*s} h{26*s} q{10*s} 0 {8*s} {-8*s} q{-2*s} {-7*s} {-14*s} {-8*s} l{-8*s} {-5*s} Z" fill="#0E1E33"/>
<rect x="{cx-35*s}" y="{cy+197*s}" width="{42*s}" height="{5.5*s}" rx="{3*s}" fill="{INK}"/>
<rect x="{cx-35*s}" y="{cy+197*s}" width="{18*s}" height="{5.5*s}" rx="{3*s}" fill="{TEAL}"/></g>
<g><path d="M{cx+6*s} {cy+186*s} q{-3*s} {13*s} {11*s} {13*s} h{27*s} q{10*s} 0 {8*s} {-8*s} q{-2*s} {-7*s} {-14*s} {-8*s} l{-8*s} {-5*s} Z" fill="#0E1E33"/>
<rect x="{cx+7*s}" y="{cy+197*s}" width="{42*s}" height="{5.5*s}" rx="{3*s}" fill="{INK}"/>
<rect x="{cx+7*s}" y="{cy+197*s}" width="{18*s}" height="{5.5*s}" rx="{3*s}" fill="{VIOLET}"/></g>'''
    left_arm = f'''<path d="M{cx-32*s} {cy+52*s} L{cx-54*s} {cy+98*s} L{cx-46*s} {cy+132*s}" fill="none" stroke="{hoodie}" stroke-width="{25*s}" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{cx-45*s}" cy="{cy+140*s}" r="{12*s}" fill="{skin}"/>
<circle cx="{cx-34*s}" cy="{cy+134*s}" r="{5.5*s}" fill="{skin}"/>'''
    hood = f'<path d="M{cx-34*s} {cy+44*s} q{34*s} {-26*s} {68*s} 0 l{-6*s} {20*s} q{-28*s} {-14*s} {-56*s} 0 Z" fill="#1D4ED8" opacity=".85"/>'
    torso = f'''<path d="M{cx-38*s} {cy+40*s} q{38*s} {-14*s} {76*s} 0 l{6*s} {66*s} q{1*s} {16*s} {-15*s} {17*s} h{-58*s} q{-16*s} {-1*s} {-15*s} {-17*s} Z" fill="{hoodie}"/>
<path d="M{cx-38*s} {cy+40*s} q{38*s} {-14*s} {76*s} 0 l{2*s} {22*s} q{-40*s} {-12*s} {-80*s} 0 Z" fill="#FFFFFF" opacity=".14"/>
<line x1="{cx}" y1="{cy+38*s}" x2="{cx}" y2="{cy+118*s}" stroke="#0B2A52" stroke-width="{3.4*s}" stroke-linecap="round" opacity=".65"/>
<circle cx="{cx}" cy="{cy+52*s}" r="{3.6*s}" fill="{AMBER}"/>
<path d="M{cx-13*s} {cy+44*s} l{-4*s} {20*s}" stroke="{INK}" stroke-width="{3.4*s}" stroke-linecap="round"/>
<path d="M{cx+13*s} {cy+44*s} l{4*s} {20*s}" stroke="{INK}" stroke-width="{3.4*s}" stroke-linecap="round"/>
<circle cx="{cx-17*s}" cy="{cy+67*s}" r="{3.4*s}" fill="{TEAL}"/><circle cx="{cx+17*s}" cy="{cy+67*s}" r="{3.4*s}" fill="{TEAL}"/>
<path d="M{cx-26*s} {cy+92*s} h{52*s} l{-7*s} {26*s} h{-38*s} Z" fill="#0B2A52" opacity=".28"/>
<path d="M{cx-26*s} {cy+92*s} h{52*s}" stroke="#0B2A52" stroke-width="{3*s}" opacity=".4"/>
<rect x="{cx-40*s}" y="{cy+116*s}" width="{84*s}" height="{9*s}" rx="{4.5*s}" fill="#0B2A52" opacity=".35"/>'''
    wx, wy = cx+88*s, cy+58*s
    right_arm = f'''<path d="M{cx+34*s} {cy+52*s} L{cx+66*s} {cy+84*s} L{wx} {wy}" fill="none" stroke="{hoodie}" stroke-width="{25*s}" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M{cx+66*s} {cy+84*s} L{wx} {wy}" fill="none" stroke="#FFFFFF" stroke-width="{7*s}" stroke-linecap="round" opacity=".18"/>'''
    hand = f'''<circle cx="{cx+102*s}" cy="{cy+42*s}" r="{12.5*s}" fill="{skin}"/>
<circle cx="{cx+92*s}" cy="{cy+32*s}" r="{5.5*s}" fill="{skin}"/>
<path d="M{cx+96*s} {cy+36*s} q{6*s} {-3*s} {11*s} {1*s}" fill="none" stroke="#D99E6E" stroke-width="{2.2*s}" stroke-linecap="round"/>'''
    head = f'''<rect x="{cx-10*s}" y="{cy+22*s}" width="{20*s}" height="{20*s}" rx="{8*s}" fill="{skin}"/>
<rect x="{cx-10*s}" y="{cy+22*s}" width="{20*s}" height="{9*s}" rx="{4*s}" fill="#D99E6E" opacity=".55"/>
<circle cx="{cx-31*s}" cy="{cy+2*s}" r="{8*s}" fill="{skin}"/><circle cx="{cx+31*s}" cy="{cy+2*s}" r="{8*s}" fill="{skin}"/>
<circle cx="{cx-31*s}" cy="{cy+2*s}" r="{3.6*s}" fill="#D99E6E"/><circle cx="{cx+31*s}" cy="{cy+2*s}" r="{3.6*s}" fill="#D99E6E"/>
<circle cx="{cx}" cy="{cy}" r="{32*s}" fill="{skin}"/>
<path d="M{cx-32*s} {cy-4*s} q{-3*s} {-32*s} {30*s} {-34*s} q{32*s} {1*s} {34*s} {30*s} q{0*s} {6*s} {-4*s} {8*s} q{-4*s} {-16*s} {-20*s} {-20*s} q{-22*s} {-5*s} {-34*s} {8*s} q{-5*s} {5*s} {-6*s} {8*s} Z" fill="#2B2118"/>
<path d="M{cx-18*s} {cy-26*s} q{16*s} {-9*s} {34*s} {-2*s}" fill="none" stroke="#4A3826" stroke-width="{4*s}" stroke-linecap="round"/>
<path d="M{cx-17*s} {cy-3*s} q{6*s} {-4*s} {12*s} {-1*s}" fill="none" stroke="#2B2118" stroke-width="{3*s}" stroke-linecap="round"/>
<path d="M{cx+6*s} {cy-4*s} q{6*s} {-3*s} {12*s} {1*s}" fill="none" stroke="#2B2118" stroke-width="{3*s}" stroke-linecap="round"/>
<circle cx="{cx-11*s}" cy="{cy+5*s}" r="{3.8*s}" fill="#1F2937"/><circle cx="{cx+12*s}" cy="{cy+5*s}" r="{3.8*s}" fill="#1F2937"/>
<circle cx="{cx-9.6*s}" cy="{cy+3.6*s}" r="{1.3*s}" fill="#FFFFFF"/><circle cx="{cx+13.4*s}" cy="{cy+3.6*s}" r="{1.3*s}" fill="#FFFFFF"/>
<path d="M{cx+1*s} {cy+8*s} q{3*s} {5*s} {-1*s} {8*s}" fill="none" stroke="#D99E6E" stroke-width="{2.4*s}" stroke-linecap="round"/>
<path d="M{cx-9*s} {cy+19*s} q{10*s} {8*s} {20*s} {-1*s}" fill="none" stroke="#1F2937" stroke-width="{3.2*s}" stroke-linecap="round"/>
<ellipse cx="{cx-20*s}" cy="{cy+15*s}" rx="{6.5*s}" ry="{4*s}" fill="{PINK}" opacity=".45"/>
<ellipse cx="{cx+21*s}" cy="{cy+15*s}" rx="{6.5*s}" ry="{4*s}" fill="{PINK}" opacity=".45"/>'''
    watch_svg = wrist_watch(wx, wy, s*1.02) if with_watch else ""
    return f'<g filter="url(#soft)">{sh}{legs}{left_arm}{hood}{torso}{right_arm}{hand}{watch_svg}{head}</g>'

def watch(cx, cy, s=1.0):
    """Standalone wearable with strap holes, crown, ECG + demo readout."""
    return f'''<g class="float" filter="url(#shadow)">
<rect x="{cx-18*s}" y="{cy-64*s}" width="{36*s}" height="{50*s}" rx="{13*s}" fill="#0F2A44"/>
<rect x="{cx-18*s}" y="{cy+16*s}" width="{36*s}" height="{50*s}" rx="{13*s}" fill="#0F2A44"/>
<circle cx="{cx}" cy="{cy-50*s}" r="{3*s}" fill="{TEAL}"/><circle cx="{cx}" cy="{cy-36*s}" r="{3*s}" fill="{TEAL}" opacity=".6"/>
<circle cx="{cx}" cy="{cy+38*s}" r="{3*s}" fill="{TEAL}"/><circle cx="{cx}" cy="{cy+52*s}" r="{3*s}" fill="{TEAL}" opacity=".6"/>
<rect x="{cx+43*s}" y="{cy-10*s}" width="{8*s}" height="{20*s}" rx="{4*s}" fill="{VIOLET}"/>
<rect x="{cx-44*s}" y="{cy-48*s}" width="{88*s}" height="{98*s}" rx="{27*s}" fill="#07182B" stroke="url(#accent)" stroke-width="{3.6*s}"/>
<rect x="{cx-36*s}" y="{cy-40*s}" width="{72*s}" height="{82*s}" rx="{20*s}" fill="#0C2138"/>
<path class="ecg" d="{ecg_path(cx-29*s, cy-16*s, 58*s, 13*s)}" fill="none" stroke="{TEAL}" stroke-width="{3.2*s}" stroke-linecap="round"/>
{T(cx, cy+16*s, "74 bpm", 16*s, INK, 900, "middle", mono=True)}
{T(cx, cy+34*s, "demo", 11*s, MUT, 700, "middle", mono=True)}</g>'''

def phone(x, y, w=168, h=318, accent=VIOLET):
    gx, gy, gr = x+w/2, y+132, 42
    arc = f"M{gx-gr} {gy} a{gr} {gr} 0 0 1 {2*gr} 0"
    dots = ""
    for r in range(2):
        for c in range(7):
            idx = r*7+c
            col = TEAL if idx < 9 else "#33506E"
            dots += f'<circle cx="{x+34+c*15.5}" cy="{y+h-72+r*17}" r="5" fill="{col}"/>'
    return f'''<g class="float2" filter="url(#shadow)">
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="32" fill="#07182B" stroke="{accent}" stroke-width="3"/>
<rect x="{x+9}" y="{y+9}" width="{w-18}" height="{h-18}" rx="24" fill="#0C2138"/>
<rect x="{x+w/2-27}" y="{y+16}" width="54" height="10" rx="5" fill="#07182B"/>
{T(x+24, y+25, "9:41", 11, MUT, 800, mono=True)}
<circle cx="{x+w-52}" cy="{y+21}" r="3" fill="{TEAL}"/><circle cx="{x+w-42}" cy="{y+21}" r="3" fill="{BLUE}"/>
<rect x="{x+w-34}" y="{y+16}" width="16" height="9" rx="2.5" fill="none" stroke="{MUT}" stroke-width="1.6"/>
<rect x="{x+w-32}" y="{y+18}" width="9" height="5" rx="1.5" fill="{TEAL}"/>
{T(gx, y+56, "NeuroPulse", 16.5, INK, 800, "middle")}
{T(gx, y+75, "local assessment · demo", 11, MUT, 600, "middle")}
<path d="{arc}" fill="none" stroke="#24405E" stroke-width="13" stroke-linecap="round"/>
<path d="{arc}" fill="none" stroke="url(#accent)" stroke-width="13" stroke-linecap="round" stroke-dasharray="92 200"/>
<g class="needle" style="transform-origin:{gx}px {gy}px">
<line x1="{gx}" y1="{gy}" x2="{gx+25}" y2="{gy-29}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>
<circle cx="{gx}" cy="{gy}" r="7" fill="{INK}"/>
{T(gx, gy+32, "demo gauge", 11, MUT, 700, "middle", mono=True)}
<circle class="breathe" cx="{x+40}" cy="{y+192}" r="16" fill="{TEAL}" fill-opacity=".2" stroke="{TEAL}" stroke-width="2.4"/>
<circle cx="{x+40}" cy="{y+192}" r="7" fill="{TEAL}"/>
{T(x+40, y+226, "breathe", 10.5, MUT, 700, "middle", mono=True)}
<rect x="{x+70}" y="{y+176}" width="{w-94}" height="13" rx="6.5" fill="#24405E"/>
<rect x="{x+70}" y="{y+176}" width="{(w-94)*.68:.0f}" height="13" rx="6.5" fill="{TEAL}"/>
<rect x="{x+70}" y="{y+200}" width="{w-94}" height="13" rx="6.5" fill="#24405E"/>
<rect x="{x+70}" y="{y+200}" width="{(w-94)*.45:.0f}" height="13" rx="6.5" fill="{VIOLET}"/>
{T(x+24, y+h-88, "assessment · 9 of 14", 11, MUT, 700, mono=True)}
{dots}
<rect x="{x+28}" y="{y+h-44}" width="{w-56}" height="28" rx="14" fill="{accent}"/>
{T(gx, y+h-25, "PDF report", 13, "#07111F", 800, "middle")}</g>'''

def cohort_field(x, y, cols=10, rows=3, cell=17, gap=7):
    cols_c = [TEAL, BLUE, VIOLET, "#33506E", PINK]
    out = ""
    for r in range(rows):
        for c in range(cols):
            col = cols_c[(r*3+c*2) % len(cols_c)]
            cls = "twinkle" if (r+c) % 3 == 0 else ""
            out += (f'<rect class="{cls}" x="{x+c*(cell+gap)}" y="{y+r*(cell+gap)}" width="{cell}" '
                    f'height="{cell}" rx="5" fill="{col}" opacity="{.45+.14*((r+c)%4)}"/>')
    return out

def nodes_cluster(cx, cy, labels_colors, s=1.0):
    pts = [(cx, cy-62*s), (cx-70*s, cy+4*s), (cx+70*s, cy+4*s), (cx-38*s, cy+66*s), (cx+40*s, cy+66*s)]
    lines = "".join(f'<line class="flow" x1="{cx}" y1="{cy}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="2.4" opacity=".8"/>'
                    for (a, b), (_, c) in zip(pts, labels_colors))
    circ = f'<circle cx="{cx}" cy="{cy}" r="{17*s}" fill="url(#accent)"/><circle class="pulse" cx="{cx}" cy="{cy}" r="{17*s}" fill="none" stroke="{TEAL}" stroke-width="2.5"/>'
    for (a, b), (lab, c) in zip(pts, labels_colors):
        circ += (f'<circle cx="{a}" cy="{b}" r="{24*s}" fill="#0C2138" stroke="{c}" stroke-width="2.6"/>'
                 f'{T(a, b+5*s, lab, 12.5*s, c, 800, "middle", mono=True)}')
    return lines + circ

def arrow(x1, y1, x2, y2, color=TEAL):
    return (f'<line class="flow" x1="{x1}" y1="{y1}" x2="{x2-12}" y2="{y2}" stroke="{color}" stroke-width="3.4" stroke-linecap="round"/>'
            f'<path d="M{x2-14} {y2-8} L{x2} {y2} L{x2-14} {y2+8} Z" fill="{color}"/>')

def heading(x, y, kicker, title, sub, kcolor=TEAL):
    return (chip(x, y, kicker, kcolor) + T(x+2, y+88, title, 40, INK, 900)
            + T(x+2, y+122, sub, 18.5, MUT, 600))

def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(content)
    print(rel, len(content))

# ---------------------------------------------------------------- HERO
def terminal_strip(x, y, w, light=False):
    ink = "#0B1B30" if light else INK
    mut = "#47617F" if light else MUT
    return f'''<g class="fade d5" filter="url(#soft)">
<rect x="{x}" y="{y}" width="{w}" height="46" rx="14" fill="{'#FFFFFF' if light else '#08172B'}" fill-opacity="{'.75' if light else '.92'}" stroke="{TEAL}" stroke-opacity=".45" stroke-width="1.6"/>
<circle cx="{x+22}" cy="{y+23}" r="5.5" fill="{PINK}"/><circle cx="{x+42}" cy="{y+23}" r="5.5" fill="{AMBER}"/><circle cx="{x+62}" cy="{y+23}" r="5.5" fill="{TEAL}"/>
{T(x+82, y+29, "$ load cohort → deltas → compare → honest report", 15.5, ink, 700, mono=True)}
<rect class="blink" x="{x+82+452}" y="{y+14}" width="9" height="19" rx="2" fill="{TEAL}"/></g>'''

def hero(light=False):
    ink = "#0B1B30" if light else INK
    mut = "#47617F" if light else MUT
    W, H = 1600, 640
    s = bg(W, H, light, avoid=[(40, 40, 790, 560), (850, 40, 700, 560)])
    s += f'''<g class="spin-slow" opacity=".45"><circle cx="1045" cy="330" r="205" fill="none" stroke="{TEAL}" stroke-opacity=".3" stroke-width="2" stroke-dasharray="4 14"/>
<circle cx="1045" cy="125" r="7" fill="{TEAL}"/><circle cx="1250" cy="330" r="6" fill="{VIOLET}"/></g>
<circle cx="1045" cy="330" r="150" fill="none" stroke="{BLUE}" stroke-opacity=".22" stroke-width="2" stroke-dasharray="3 10"/>'''
    s += f'<g class="fade d2" filter="url(#shadow)"><rect x="850" y="52" width="694" height="536" rx="38" fill="url(#glass)" stroke="{TEAL}" stroke-opacity=".42" stroke-width="1.8"/></g>'
    # ensemble cluster with breathing room, top-right of panel, clear of head and phone
    s += f'<path class="flow" d="M1092 282 C 1150 240, 1180 215, 1212 192" fill="none" stroke="{TEAL}" stroke-width="3"/>'
    s += f'<path class="flow" d="M1310 190 C 1350 205, 1372 222, 1392 248" fill="none" stroke="{VIOLET}" stroke-width="3"/>'
    s += f'<g class="fade d3">{nodes_cluster(1246, 158, [("RF", TEAL), ("XGB", BLUE), ("LGB", VIOLET), ("CV", PINK), ("PDF", AMBER)], s=0.92)}</g>'
    s += T(1246, 262, "model comparison", 14, mut, 800, "middle", mono=True)
    # character with watch strapped on raised wrist
    s += f'<g class="fade d3">{person(992, 212, 1.08)}</g>'
    s += f'<path class="flow" d="M1096 276 C 1210 300, 1300 300, 1376 330" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    s += f'<path class="flow" d="M936 250 C 905 210, 892 170, 890 132" fill="none" stroke="{VIOLET}" stroke-width="3"/>'
    s += f'<g class="fade d4">{phone(1370, 240, 162, 330)}</g>'
    s += f'<g class="float">{chip(876, 92, "HR", TEAL, 74, light=light)}</g>'
    s += f'<g class="float2">{chip(1436, 92, "EDA", VIOLET, 84, light=light)}</g>'
    s += f'<g class="float">{chip(1196, 470, "TEMP", PINK, 96, light=light)}</g>'
    s += T(892, 492, "6 cohorts × 100 synthetic", 15, mut, 700, mono=True)
    s += cohort_field(892, 506, cols=9, rows=2, cell=16, gap=7)
    # left text column
    s += f'<g class="fade">{chip(84, 62, "● SYNTHETIC DATA · EDUCATIONAL ONLY", VIOLET, 430, light=light)}</g>'
    s += f'<g class="fade d1">{T(84, 184, "Stress-Predict Dataset", 62, ink, 900)}</g>'
    s += f'''<g class="fade d1"><text x="84" y="264" font-family="{FONT}" font-size="62" font-weight="900" fill="url(#accent)">by Ayano</text></g>'''
    s += f'<g class="fade d2">{T(86, 314, "A 600-record synthetic wearable dataset, a research", 23, mut, 600)}{T(86, 346, "notebook, and a local-first assessment app —", 23, mut, 600)}{T(86, 378, "built to learn, not to diagnose.", 23, mut, 600)}</g>'
    chips = [("HR", TEAL), ("RR", BLUE), ("EDA", VIOLET), ("TEMP", PINK), ("PSS", AMBER), ("STAI", TEAL)]
    x = 86
    s += '<g class="fade d3">'
    for lab, c in chips:
        w = len(lab)*11 + 34
        s += chip(x, 402, lab, c, w, light=light); x += w + 14
    s += '</g>'
    stats = [("600", "synthetic rows", TEAL), ("17", "columns", BLUE), ("300 / 300", "balanced labels", VIOLET), ("0", "real people", PINK)]
    x = 86
    s += '<g class="fade d4">'
    for num, lab, c in stats:
        w = 168 if len(num) > 4 else 128
        s += card(x, 456, w, 88, c, 18)
        s += T(x+20, 500, num, 30, ink, 900) + T(x+20, 526, lab, 14.5, mut, 700)
        x += w + 16
    s += '</g>'
    s += terminal_strip(86, 560, 640, light)
    s += T(86, 630, "Muhammad Ayan Ali · @Ayyano", 15, mut, 700, mono=True)
    return svg(W, H, "Stress-Predict Dataset by Ayano — synthetic educational dataset, not clinical data", s, light)

def hero_mobile(light=False):
    ink = "#0B1B30" if light else INK
    mut = "#47617F" if light else MUT
    W, H = 900, 1120
    s = bg(W, H, light, avoid=[(30, 30, 840, 420), (30, 430, 840, 690)])
    s += f'<g class="fade">{chip(56, 48, "● SYNTHETIC DATA · EDUCATIONAL ONLY", VIOLET, 430, light=light)}</g>'
    s += f'<g class="fade d1">{T(56, 162, "Stress-Predict", 64, ink, 900)}{T(56, 232, "Dataset", 64, ink, 900)}</g>'
    s += f'''<g class="fade d1"><text x="56" y="302" font-family="{FONT}" font-size="64" font-weight="900" fill="url(#accent)">by Ayano</text></g>'''
    s += f'<g class="fade d2">{T(58, 350, "600 synthetic records · research notebook ·", 22, mut, 600)}{T(58, 380, "local-first app — built to learn, not to diagnose.", 22, mut, 600)}</g>'
    # scene panel
    s += f'<g class="fade d2" filter="url(#shadow)"><rect x="48" y="412" width="804" height="404" rx="36" fill="url(#glass)" stroke="{TEAL}" stroke-opacity=".42" stroke-width="1.8"/></g>'
    s += f'<circle cx="300" cy="620" r="168" fill="none" stroke="{TEAL}" stroke-opacity=".28" stroke-width="2" stroke-dasharray="4 13"/>'
    s += f'<path class="flow" d="M392 566 C 470 520, 520 500, 576 492" fill="none" stroke="{TEAL}" stroke-width="3"/>'
    s += f'<path class="flow" d="M398 584 C 500 610, 580 620, 648 636" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    s += f'<g class="fade d3">{person(292, 512, 1.02)}</g>'
    s += f'<g class="fade d3">{nodes_cluster(618, 516, [("RF", TEAL), ("XGB", BLUE), ("LGB", VIOLET), ("CV", PINK), ("PDF", AMBER)], s=0.86)}</g>'
    s += T(618, 612, "model comparison", 14, mut, 800, "middle", mono=True)
    s += f'<g class="float">{chip(76, 442, "HR", TEAL, 74, light=light)}</g>'
    s += f'<g class="float2">{chip(736, 442, "EDA", VIOLET, 84, light=light)}</g>'
    s += T(84, 758, "6 cohorts × 100 synthetic", 15, mut, 700, mono=True)
    s += cohort_field(84, 772, cols=9, rows=1, cell=16, gap=7)
    s += f'<g class="float">{chip(700, 748, "TEMP", PINK, 96, light=light)}</g>'
    # stat grid 2x2
    stats = [("600", "synthetic rows", TEAL), ("17", "columns", BLUE), ("300 / 300", "balanced labels", VIOLET), ("0", "real people", PINK)]
    s += '<g class="fade d4">'
    for i, (num, lab, c) in enumerate(stats):
        cx = 56 + (i % 2) * 404
        cy = 836 + (i // 2) * 108
        s += card(cx, cy, 384, 96, c, 20)
        s += T(cx+28, cy+52, num, 36, ink, 900) + T(cx+28, cy+80, lab, 16, mut, 700)
    s += '</g>'
    s += terminal_strip(56, 1056, 640, light)
    s += T(844, 1085, "@Ayyano", 15, mut, 700, "end", mono=True)
    return svg(W, H, "Stress-Predict Dataset by Ayano — synthetic educational dataset, not clinical data (mobile)", s, light)


# ---------------------------------------------------------------- AT A GLANCE
def at_a_glance():
    W, H = 1200, 500
    s = bg(W, H)
    s += heading(56, 44, "THE STORY IN ONE STRIP", "From synthetic signals to honest reports",
                 "Every stage is educational — generated data in, learning out. No real people, no diagnosis.")
    steps = [
        ("Synthetic cohort", ["600 generated", "records, 6 cohorts"], TEAL),
        ("Wearable signals", ["HR · RR · EDA · TEMP", "+ PSS / STAI scores"], BLUE),
        ("Baseline deltas", ["change from rest,", "not raw values alone"], VIOLET),
        ("Model comparison", ["ensembles + CV,", "compared fairly"], PINK),
        ("Reports", ["charts + PDF,", "clearly labelled"], AMBER),
    ]
    x, y, w, h, gap = 48, 212, 204, 238, 20
    for i, (title, lines, c) in enumerate(steps):
        cx = x + i*(w+gap)
        s += f'<g class="fade d{i+1 if i<5 else 5}">'
        s += card(cx, y, w, h, c)
        s += badge_num(cx+30, y+34, i+1, c)
        # mini-figure zone
        fy = y + 62
        if i == 0:
            s += cohort_field(cx+34, fy+6, cols=6, rows=3, cell=15, gap=7)
            s += T(cx+w/2, fy+86, "S001 … S600", 13.5, MUT, 700, "middle", mono=True)
        elif i == 1:
            s += watch(cx+w/2, fy+44, 0.72)
        elif i == 2:
            for j, (lab, bh, bc) in enumerate([("rest", 30, BLUE), ("task", 62, PINK), ("Δ", 44, TEAL)]):
                bx = cx + 38 + j*52
                s += f'<rect x="{bx}" y="{fy+78-bh}" width="34" height="{bh}" rx="8" fill="{bc}" opacity=".9"/>'
                s += T(bx+17, fy+98, lab, 13, MUT, 700, "middle", mono=True)
            s += f'<line x1="{cx+26}" y1="{fy+78}" x2="{cx+w-26}" y2="{fy+78}" stroke="{FAINT}" stroke-width="2"/>'
        elif i == 3:
            s += nodes_cluster(cx+w/2, fy+38, [("RF", TEAL), ("XGB", BLUE), ("LGB", VIOLET), ("CV", PINK), ("Σ", AMBER)], s=0.7)
        else:
            px, py = cx+w/2-42, fy
            s += f'''<g filter="url(#soft)"><rect x="{px}" y="{py}" width="84" height="104" rx="10" fill="#FAF6EF"/>
<path d="M{px+58} {py} h16 a10 10 0 0 1 10 10 v14 Z" fill="#D8E4F2"/>
<rect x="{px+14}" y="{py+18}" width="40" height="9" rx="4.5" fill="{PINK}"/>
<rect x="{px+14}" y="{py+38}" width="56" height="7" rx="3.5" fill="#B9C9DE"/>
<rect x="{px+14}" y="{py+52}" width="48" height="7" rx="3.5" fill="#B9C9DE"/></g>'''
            s += spark(px+14, py+66, 56, 26, TEAL, seed=7, fill_area=False)
        s += T(cx+w/2, y+186, title, 19, INK, 800, "middle")
        for j, ln in enumerate(lines):
            s += T(cx+w/2, y+210+j*19, ln, 14.5, MUT, 600, "middle")
        s += '</g>'
        if i < 4:
            s += arrow(cx+w+2, y+96, cx+w+gap-2, y+96, steps[i+1][2])
    s += T(W/2, H-22, "synthetic in · synthetic out · honest labels throughout", 15, FAINT, 700, "middle", mono=True)
    return svg(W, H, "At a glance: synthetic cohort to wearable signals to baseline deltas to model comparison to reports", s)

# ---------------------------------------------------------------- DELIVERABLES
def deliverables():
    W, H = 1200, 644
    s = bg(W, H)
    s += heading(56, 44, "THREE DELIVERABLES", "One repo, three ways to learn",
                 "Dataset, notebook and desktop app are distinct — use each on its own terms.")
    cards = [
        ("Synthetic dataset", "600 rows · 17 columns", TEAL,
         ["CSV + raw-signal ZIP", "balanced 300 / 300 labels", "education & prototyping"]),
        ("Research notebook", "finally.ipynb", BLUE,
         ["baseline-delta features", "model comparison + CV", "charts & PDF reports"]),
        ("NeuroPulse app", "inside the ZIP · local-first", VIOLET,
         ["14-step assessment", "FastAPI + SQLite + PDF", "optional Electron shell"]),
    ]
    x, y, w, h, gap = 48, 196, 352, 376, 24
    for i, (title, sub, c, bullets) in enumerate(cards):
        cx = x + i*(w+gap)
        s += f'<g class="fade d{i+1}">'
        s += card(cx, y, w, h, c, 24)
        # mock zone
        mx, my, mw, mh = cx+28, y+30, w-56, 168
        s += f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="16" fill="#08172B" stroke="{c}" stroke-opacity=".4"/>'
        if i == 0:  # table mock
            heads = ["ID", "HR", "EDA", "Label"]
            colw = [62, 72, 72, 80]
            hx = mx+16
            for hd, cw in zip(heads, colw):
                s += T(hx+8, my+34, hd, 14, c, 800, mono=True); hx += cw
            s += f'<line x1="{mx+14}" y1="{my+46}" x2="{mx+mw-14}" y2="{my+46}" stroke="{c}" stroke-opacity=".5" stroke-width="2"/>'
            rows = [["S001", "74.26", "3.974", "1"], ["S002", "69.82", "1.640", "0"], ["⋯", "⋯", "⋯", "⋯"]]
            for r, row in enumerate(rows):
                ry = my + 72 + r*30
                if r % 2 == 0:
                    s += f'<rect x="{mx+12}" y="{ry-20}" width="{mw-24}" height="30" rx="8" fill="#FFFFFF" opacity=".05"/>'
                hx = mx+16
                for val, cw in zip(row, colw):
                    col = TEAL if val == "1" else (PINK if val == "0" else MUT)
                    s += T(hx+8, ry, val, 14.5, col, 700, mono=True); hx += cw
            s += T(mx+16, my+mh-14, "verified S001–S002 · synthetic", 12.5, FAINT, 600, mono=True)
        elif i == 1:  # notebook cells mock
            for r, (tag, lines) in enumerate([("In [1]", 2), ("In [2]", 3), ("Out", 1)]):
                cy0 = my + 18 + r*50
                s += f'<rect x="{mx+14}" y="{cy0}" width="{mw-28}" height="42" rx="10" fill="#FFFFFF" opacity=".05" stroke="{c}" stroke-opacity=".3"/>'
                s += T(mx+26, cy0+27, tag, 13, c, 800, mono=True)
                for ln in range(lines):
                    s += f'<rect x="{mx+92}" y="{cy0+11+ln*12}" width="{132-ln*34}" height="7" rx="3.5" fill="{[TEAL,BLUE,VIOLET][ln]}" opacity=".75"/>'
            s += f'<rect x="{mx+mw-118}" y="{my+mh-52}" width="104" height="40" rx="10" fill="#08172B" stroke="{TEAL}" stroke-opacity=".45"/>'
            s += spark(mx+mw-108, my+mh-44, 84, 24, TEAL, seed=3, fill_area=False)
        else:  # app window mock
            s += f'''<circle cx="{mx+24}" cy="{my+24}" r="6" fill="{PINK}"/><circle cx="{mx+46}" cy="{my+24}" r="6" fill="{AMBER}"/><circle cx="{mx+68}" cy="{my+24}" r="6" fill="{TEAL}"/>
<rect x="{mx+92}" y="{my+15}" width="150" height="18" rx="9" fill="#FFFFFF" opacity=".08"/>
{T(mx+104, my+28, "127.0.0.1:8765", 12, MUT, 600, mono=True)}'''
            gx, gy, gr = mx+86, my+112, 42
            s += f'''<path d="M{gx-gr} {gy} a{gr} {gr} 0 0 1 {2*gr} 0" fill="none" stroke="#24405E" stroke-width="12" stroke-linecap="round"/>
<path d="M{gx-gr} {gy} a{gr} {gr} 0 0 1 {2*gr} 0" fill="none" stroke="url(#accent)" stroke-width="12" stroke-linecap="round" stroke-dasharray="92 200"/>
<line x1="{gx}" y1="{gy}" x2="{gx+24}" y2="{gy-28}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
{T(gx, gy+30, "demo", 12, MUT, 700, "middle", mono=True)}'''
            for r in range(3):
                ry = my + 66 + r*36
                s += f'<rect x="{mx+152}" y="{ry}" width="{mw-176}" height="24" rx="8" fill="#FFFFFF" opacity=".06"/>'
                s += f'<circle cx="{mx+168}" cy="{ry+12}" r="6" fill="{[TEAL,BLUE,VIOLET][r]}"/>'
                s += f'<rect x="{mx+184}" y="{ry+8}" width="{mw-236-r*22}" height="8" rx="4" fill="{MUT}" opacity=".65"/>'
        s += T(cx+30, y+240, title, 25, INK, 900)
        s += T(cx+30, y+266, sub, 15.5, c, 700, mono=True)
        for j, b in enumerate(bullets):
            by = y + 298 + j*26
            s += f'<circle cx="{cx+38}" cy="{by-5}" r="4.5" fill="{c}"/>'
            s += T(cx+54, by, b, 16, MUT, 600)
        s += '</g>'
    s += T(W/2, H-24, "distinct deliverables · synthetic data · local-first app · no cloud inference required",
           15, FAINT, 700, "middle", mono=True)
    return svg(W, H, "Three deliverables: synthetic dataset, research notebook, NeuroPulse desktop app", s)

# ---------------------------------------------------------------- SIGNALS ANATOMY
def signals():
    W, H = 1200, 720
    s = bg(W, H)
    s += heading(56, 40, "SIGNALS ANATOMY", "What each synthetic signal represents",
                 "Wearable-style channels plus questionnaire scores — generated values, real learning structure.")
    s += card(56, 196, 330, 452, TEAL, 26)
    s += f'<circle cx="221" cy="380" r="130" fill="none" stroke="{TEAL}" stroke-opacity=".3" stroke-width="2" stroke-dasharray="4 12"/>'
    s += person(198, 272, 1.0)
    s += f'<path class="ecg" d="{ecg_path(96, 572, 250, 20)}" fill="none" stroke="{TEAL}" stroke-width="3.6" stroke-linecap="round"/>'
    s += T(221, 622, "synthetic participant", 15, MUT, 700, "middle", mono=True)
    # animated leader lines from the wrist watch to each signal card
    for (tx, ty, c) in [(420, 290, TEAL), (776, 290, BLUE), (420, 496, VIOLET), (776, 496, PINK)]:
        s += f'<path class="flow" d="M292 330 C 350 {ty}, 380 {ty}, {tx-6} {ty}" fill="none" stroke="{c}" stroke-width="2.6" opacity=".75"/>'
        s += f'<circle class="pulse" cx="{tx-6}" cy="{ty}" r="5" fill="{c}"/>'
    sigs = [
        ("HR", "heart rate", "rest + Stroop / interview /", "hyperventilation tasks", TEAL, 11),
        ("RR", "respiration rate", "resting + stress", "breathing rate", BLUE, 12),
        ("EDA", "electrodermal activity", "mean skin conductance", "in microsiemens (µS)", VIOLET, 13),
        ("TEMP", "skin temperature", "peripheral temperature", "in degrees Celsius", PINK, 14),
    ]
    for i, (code, name, l1, l2, c, seed) in enumerate(sigs):
        cx = 420 + (i % 2) * 356
        cy = 196 + (i // 2) * 206
        s += f'<g class="fade d{i+1}">'
        s += card(cx, cy, 332, 188, c, 22)
        s += f'<circle cx="{cx+46}" cy="{cy+46}" r="27" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-width="2.4"/>'
        s += T(cx+46, cy+53, code, 16 if len(code) < 4 else 13, c, 900, "middle", mono=True)
        s += T(cx+88, cy+42, name, 19.5, INK, 800)
        s += T(cx+88, cy+66, l1, 14.5, MUT, 600)
        s += T(cx+88, cy+86, l2, 14.5, MUT, 600)
        unit = {"HR": "bpm · demo", "RR": "brpm · demo", "EDA": "µS · demo", "TEMP": "°C · demo"}[code]
        s += chip(cx+332-122, cy-17, unit, c, 108)
        s += spark(cx+30, cy+104, 272, 58, c, seed=seed)
        s += '</g>'
    # questionnaire strip
    s += card(420, 614, 688, 64, AMBER, 18)
    s += chip(444, 629, "PSS 0–40", AMBER, 128)
    s += T(588, 652, "perceived stress score", 16, MUT, 600)
    s += chip(836, 629, "STAI 20–80", TEAL, 142)
    s += T(994, 652, "state + trait", 16, MUT, 600)
    s += T(56, 692, "questionnaire scores sit beside the signals — context, not diagnosis", 14.5, FAINT, 700, mono=True)
    return svg(W, H, "Signals anatomy: HR, RR, EDA, TEMP and PSS/STAI questionnaire scores", s)

# ---------------------------------------------------------------- JOURNEYS
def journey(kicker, title, sub, steps, label, H=520):
    W = 1200
    s = bg(W, H)
    s += heading(56, 44, kicker, title, sub)
    n = len(steps)
    gap = 18
    w = (W - 96 - gap*(n-1)) / n
    y, h = 212, 248
    for i, (name, lines, c, kind) in enumerate(steps):
        cx = 48 + i*(w+gap)
        s += f'<g class="fade d{min(i+1,5)}">'
        s += card(cx, y, w, h, c)
        s += badge_num(cx+30, y+34, i+1, c)
        fy = y + 58
        mx = cx + w/2
        if kind == "csv":
            s += f'<rect x="{mx-44}" y="{fy}" width="88" height="96" rx="12" fill="#08172B" stroke="{c}" stroke-width="2.4"/>'
            for r in range(4):
                s += f'<line x1="{mx-32}" y1="{fy+24+r*20}" x2="{mx+32}" y2="{fy+24+r*20}" stroke="{[TEAL,BLUE,VIOLET,PINK][r]}" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
            s += T(mx, fy+114, ".csv", 13.5, c, 800, "middle", mono=True)
        elif kind == "clean":
            for r in range(4):
                s += f'<circle cx="{mx-40}" cy="{fy+18+r*24}" r="7" fill="{TEAL if r<3 else AMBER}"/>'
                s += f'<rect x="{mx-22}" y="{fy+13+r*24}" width="{66-r*9}" height="9" rx="4.5" fill="{MUT}" opacity=".7"/>'
            s += T(mx, fy+114, "audit ✓", 13.5, c, 800, "middle", mono=True)
        elif kind == "delta":
            for j, (lab, bh, bc) in enumerate([("rest", 34, BLUE), ("task", 72, PINK), ("Δ", 52, TEAL)]):
                bx = mx - 62 + j*46
                s += f'<rect x="{bx}" y="{fy+88-bh}" width="32" height="{bh}" rx="8" fill="{bc}"/>'
                s += T(bx+16, fy+110, lab, 13, MUT, 700, "middle", mono=True)
        elif kind == "models":
            s += nodes_cluster(mx, fy+44, [("RF", TEAL), ("XGB", BLUE), ("LGB", VIOLET), ("CV", PINK), ("Σ", AMBER)], s=0.7)
        elif kind == "charts":
            s += spark(mx-58, fy+8, 116, 66, c, seed=21)
            for j, bh in enumerate([26, 48, 36, 60]):
                s += f'<rect x="{mx-56+j*30}" y="{fy+112-bh}" width="20" height="{bh}" rx="6" fill="{[TEAL,BLUE,VIOLET,PINK][j]}" opacity=".9"/>'
        elif kind == "pdf":
            px = mx-40
            s += f'''<g filter="url(#soft)"><rect x="{px}" y="{fy}" width="80" height="102" rx="10" fill="#FAF6EF"/>
<path d="M{px+56} {fy} h14 a10 10 0 0 1 10 10 v14 Z" fill="#D8E4F2"/>
<rect x="{px+13}" y="{fy+18}" width="38" height="9" rx="4.5" fill="{PINK}"/>
<rect x="{px+13}" y="{fy+38}" width="54" height="7" rx="3.5" fill="#B9C9DE"/>
<rect x="{px+13}" y="{fy+52}" width="46" height="7" rx="3.5" fill="#B9C9DE"/></g>'''
            s += spark(px+13, fy+66, 54, 24, TEAL, seed=8, fill_area=False)
        elif kind == "welcome":
            s += person(mx-20, fy+16, 0.47)
            s += f'<rect x="{mx+22}" y="{fy+6}" width="62" height="34" rx="14" fill="{c}"/>'
            s += T(mx+53, fy+28, "hello!", 14, "#07111F", 800, "middle")
        elif kind == "steps":
            for r in range(4):
                ry = fy + 8 + r*27
                s += f'<rect x="{mx-58}" y="{ry}" width="116" height="20" rx="10" fill="#FFFFFF" opacity=".07"/>'
                s += f'<circle cx="{mx-42}" cy="{ry+10}" r="6" fill="{TEAL if r<2 else c}"/>'
                s += f'<rect x="{mx-28}" y="{ry+6}" width="{62-r*8}" height="8" rx="4" fill="{MUT}" opacity=".75"/>'
        elif kind == "brain":
            s += nodes_cluster(mx, fy+44, [("API", TEAL), ("ML", BLUE), ("Δ", VIOLET), ("Σ", PINK), ("PDF", AMBER)], s=0.7)
        elif kind == "vault":
            vx, vy = mx-46, fy+6
            s += f'''<g filter="url(#soft)"><ellipse cx="{mx}" cy="{vy+16}" rx="46" ry="16" fill="#0C2138" stroke="{c}" stroke-width="2.6"/>
<path d="M{vx} {vy+16} v62 a46 16 0 0 0 92 0 v-62" fill="#0C2138" stroke="{c}" stroke-width="2.6"/>
<path d="M{vx} {vy+47} a46 16 0 0 0 92 0" fill="none" stroke="{c}" stroke-opacity=".6" stroke-width="2.4"/>
<circle cx="{mx}" cy="{vy+52}" r="11" fill="{c}"/><rect x="{mx-3}" y="{vy+52}" width="6" height="14" rx="3" fill="#07111F"/></g>'''
        elif kind == "gauge":
            gx, gy, gr = mx, fy+66, 52
            s += f'''<path d="M{gx-gr} {gy} a{gr} {gr} 0 0 1 {2*gr} 0" fill="none" stroke="#24405E" stroke-width="14" stroke-linecap="round"/>
<path d="M{gx-gr} {gy} a{gr} {gr} 0 0 1 {2*gr} 0" fill="none" stroke="url(#accent)" stroke-width="14" stroke-linecap="round" stroke-dasharray="112 240"/>
<line x1="{gx}" y1="{gy}" x2="{gx+30}" y2="{gy-34}" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>
<circle cx="{gx}" cy="{gy}" r="8" fill="{INK}"/>'''
        s += T(mx, y+196, name, 18.5, INK, 800, "middle")
        for j, ln in enumerate(lines):
            s += T(mx, y+220+j*19, ln, 14, MUT, 600, "middle")
        s += '</g>'
        if i < n-1:
            s += arrow(cx+w+1, y+92, cx+w+gap-1, y+92, steps[i+1][2])
    s += T(W/2, H-22, "illustrated workflow · synthetic data throughout", 15, FAINT, 700, "middle", mono=True)
    return svg(W, H, label, s)

def notebook_journey():
    steps = [
        ("Load / generate", ["find a CSV or build", "the synthetic set"], TEAL, "csv"),
        ("Clean & audit", ["missing values,", "outlier checks"], BLUE, "clean"),
        ("Delta features", ["change from", "resting baseline"], VIOLET, "delta"),
        ("Compare models", ["ensembles, tuning,", "stratified CV"], PINK, "models"),
        ("Charts & PDF", ["evaluation visuals,", "labelled reports"], AMBER, "pdf"),
    ]
    return journey("NOTEBOOK JOURNEY", "finally.ipynb, step by step",
                   "A teaching pipeline: every stage visible, every metric tied to synthetic data.",
                   steps, "Notebook journey: load, clean, delta features, compare models, charts and PDF")

def app_journey():
    steps = [
        ("Welcome", ["guided start,", "three themes"], TEAL, "welcome"),
        ("14-step assessment", ["questionnaire +", "signal inputs"], BLUE, "steps"),
        ("FastAPI brain", ["local inference,", "soft-voting model"], VIOLET, "brain"),
        ("Results", ["dashboard gauge,", "prior-visit context"], PINK, "gauge"),
        ("Saved + PDF", ["SQLite records,", "downloadable report"], AMBER, "vault"),
    ]
    return journey("APP JOURNEY", "NeuroPulse desktop app, end to end",
                   "Local-first by design: browser or Electron window, backend on 127.0.0.1:8765.",
                   steps, "App journey: welcome, 14-step assessment, FastAPI, results, SQLite and PDF")

# ---------------------------------------------------------------- ARCHITECTURE
def architecture():
    W, H = 1200, 660
    s = bg(W, H)
    s += heading(56, 40, "SYSTEM ARCHITECTURE", "Two independent paths, one honest label",
                 "The notebook never imports the app; the app never needs the notebook. Both run on synthetic data.")
    # lane A notebook
    s += card(56, 196, 1088, 196, TEAL, 26)
    s += chip(84, 216, "PATH A · RESEARCH NOTEBOOK", TEAL, 330)
    lane_a = [("finally.ipynb", "Jupyter pipeline", TEAL, "csv"),
              ("scikit-learn", "+ XGBoost / LightGBM", BLUE, "models"),
              ("Dash dashboard", "optional cell · see warning", VIOLET, "charts"),
              ("PDF reports", "ReportLab output", AMBER, "pdf")]
    for i, (name, sub, c, kind) in enumerate(lane_a):
        cx = 92 + i*268
        s += f'<rect x="{cx}" y="268" width="236" height="96" rx="18" fill="#08172B" stroke="{c}" stroke-opacity=".55" stroke-width="1.8"/>'
        s += f'<circle cx="{cx+34}" cy="300" r="15" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-width="2.2"/>'
        s += T(cx+34, 306, str(i+1), 14, c, 900, "middle")
        s += T(cx+60, 298, name, 18.5, INK, 800)
        s += T(cx+60, 322, sub, 13.5, MUT, 600)
        s += spark(cx+24, 332, 188, 24, c, seed=30+i, fill_area=False)
        if i < 3:
            s += arrow(cx+238, 316, cx+266, 316, lane_a[i+1][2])
    # lane B app
    s += card(56, 424, 1088, 196, VIOLET, 26)
    s += chip(84, 444, "PATH B · NEUROPULSE APP (ZIP)", VIOLET, 356)
    lane_b = [("Static frontend", "HTML · CSS · JS · Canvas", BLUE),
              ("FastAPI backend", "127.0.0.1:8765 · Pydantic", TEAL),
              ("SQLite records", "local file, unencrypted", PINK),
              ("Electron shell", "optional desktop window", AMBER)]
    for i, (name, sub, c) in enumerate(lane_b):
        cx = 92 + i*268
        s += f'<rect x="{cx}" y="496" width="236" height="96" rx="18" fill="#08172B" stroke="{c}" stroke-opacity=".55" stroke-width="1.8"/>'
        s += f'<circle cx="{cx+34}" cy="528" r="15" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-width="2.2"/>'
        s += T(cx+34, 534, str(i+1), 14, c, 900, "middle")
        s += T(cx+60, 526, name, 18.5, INK, 800)
        s += T(cx+60, 550, sub, 13.5, MUT, 600)
        s += spark(cx+24, 560, 188, 24, c, seed=40+i, fill_area=False)
        if i < 3:
            s += arrow(cx+238, 544, cx+266, 544, lane_b[i+1][2])
    s += T(W/2, H-18, "no cloud inference required · backend has no auth — keep it on loopback", 15, FAINT, 700, "middle", mono=True)
    return svg(W, H, "Architecture: notebook path and NeuroPulse app path", s)

# ---------------------------------------------------------------- DATA FLOW
def data_flow():
    W, H = 1200, 540
    s = bg(W, H)
    s += heading(56, 44, "DATA FLOW", "Signals become deltas, deltas become lessons",
                 "Baseline-relative features are the heart of the teaching pipeline.")
    steps = [
        ("Raw channels", ["HR · RR · EDA · TEMP", "PSS / STAI context"], TEAL, "csv"),
        ("Resting baseline", ["each record's own", "calm reference"], BLUE, "gauge"),
        ("Delta features", ["task minus rest,", "the learnable signal"], VIOLET, "delta"),
        ("Ensemble vote", ["soft voting across", "compared models"], PINK, "models"),
        ("Labelled report", ["charts + PDF with", "synthetic disclaimer"], AMBER, "pdf"),
    ]
    # reuse journey body by temporary heading swap: build manually via journey()
    return journey("DATA FLOW", "Signals become deltas, deltas become lessons",
                   "Baseline-relative features are the heart of the teaching pipeline.",
                   steps, "Data flow: raw channels, baseline, delta features, ensemble, report", H=520)

# ---------------------------------------------------------------- SCHEMA
def schema():
    W, H = 1200, 620
    s = bg(W, H)
    s += heading(56, 40, "DATASET SCHEMA", "17 columns, six readable groups",
                 "One row per synthetic record — S001 to S600, balanced labels, zero real people.")
    groups = [
        ("Identity", ["Participant_ID", "Assigned Name", "Age", "Gender"], TEAL),
        ("Questionnaires", ["PSS Score (0–40)", "STAI-State (20–80)", "STAI-Trait (20–80)"], AMBER),
        ("Cardiac", ["HR (rest)", "Stroop HR", "Interview HR", "Hyperventilation HR"], PINK),
        ("Respiration", ["RR (rest)", "Stress Resp Rate"], BLUE),
        ("Electrodermal + thermal", ["Mean EDA (µS)", "Skin Temp (°C)"], VIOLET),
        ("Outcome", ["Label (0 / 1)", "Time"], TEAL),
    ]
    for i, (name, cols, c) in enumerate(groups):
        cx = 56 + (i % 3) * 372
        cy = 196 + (i // 3) * 196
        s += f'<g class="fade d{min(i+1,5)}">'
        s += card(cx, cy, 348, 176, c, 22)
        s += f'<circle cx="{cx+38}" cy="{cy+40}" r="19" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-width="2.4"/>'
        s += T(cx+38, cy+47, str(len(cols)), 17, c, 900, "middle")
        s += T(cx+70, cy+48, name, 19, INK, 800)
        for j, col in enumerate(cols):
            yy = cy + 84 + j*24
            s += f'<rect x="{cx+28}" y="{yy-15}" width="{min(292, len(col)*8.6+30):.0f}" height="21" rx="10.5" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".4"/>'
            s += T(cx+42, yy, col, 13.5, MUT, 700, mono=True)
        s += spark(cx+224, cy+96, 100, 52, c, seed=50+i)
        s += '</g>'
    s += T(W/2, H-20, "4 + 3 + 4 + 2 + 2 + 2 = 17 columns · all values synthetic", 15.5, FAINT, 700, "middle", mono=True)
    return svg(W, H, "Dataset schema: 17 columns in six groups", s)

# ---------------------------------------------------------------- COMPOSITION
def composition():
    W, H = 1200, 560
    s = bg(W, H)
    s += heading(56, 44, "DATASET COMPOSITION", "Balanced by construction",
                 "Only verified counts — generated structure, not measured people.")
    # donut
    cx, cy, r = 250, 340, 104
    s += card(56, 206, 400, 318, TEAL, 26)
    s += f'''<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PINK}" stroke-width="42" opacity=".9"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TEAL}" stroke-width="42" stroke-dasharray="{math.pi*r:.0f} {math.pi*r:.0f}" transform="rotate(-90 {cx} {cy})"/>'''
    s += T(cx, cy-8, "600", 52, INK, 900, "middle")
    s += T(cx, cy+28, "synthetic rows", 16, MUT, 700, "middle")
    s += f'<circle cx="{cx-118}" cy="{cy+158}" r="8" fill="{TEAL}"/>'
    s += T(cx-102, cy+164, "label 1 · 300", 15.5, MUT, 700)
    s += f'<circle cx="{cx+28}" cy="{cy+158}" r="8" fill="{PINK}"/>'
    s += T(cx+44, cy+164, "label 0 · 300", 15.5, MUT, 700)
    # cohort bars
    s += card(488, 206, 656, 318, VIOLET, 26)
    s += T(524, 252, "Six demographic cohorts × 100 records", 21, INK, 800)
    for i in range(6):
        by = 282 + i*38
        c = [TEAL, BLUE, VIOLET, PINK, AMBER, TEAL][i]
        s += T(524, by+18, f"C{i+1}", 15, MUT, 800, mono=True)
        s += f'<rect x="566" y="{by}" width="430" height="24" rx="12" fill="#24405E"/>'
        s += f'<rect class="fade d{i+1 if i<5 else 5}" x="566" y="{by}" width="430" height="24" rx="12" fill="{c}" opacity=".92"/>'
        s += T(1012, by+18, "100", 15.5, INK, 800, mono=True)
    s += T(524, 282+6*38+2, "17 columns · 0 real people · layout inspired by italha-d",
           14.5, FAINT, 700, mono=True)
    return svg(W, H, "Dataset composition: 600 synthetic rows, balanced labels, six cohorts", s)

# ---------------------------------------------------------------- DECORATIONS
def divider():
    W, H = 1200, 90
    s = f'<rect width="{W}" height="{H}" rx="24" fill="url(#bg)"/>'
    s += f'<path class="ecg" d="{ecg_path(56, 45, 1150, 24)}" fill="none" stroke="url(#accent)" stroke-width="3.6" stroke-linecap="round"/>'
    for i, c in enumerate([TEAL, BLUE, VIOLET]):
        s += f'<circle class="pulse" cx="{300+i*290}" cy="45" r="6" fill="{c}"/>'
    return svg(W, H, "Animated ECG divider", s)

def footer():
    W, H = 1200, 240
    s = bg(W, H, avoid=[(280, 20, 640, 190)])
    s += f'<path class="ecg" d="{ecg_path(330, 62, 540, 22)}" fill="none" stroke="url(#accent)" stroke-width="3.6" stroke-linecap="round"/>'
    s += T(W/2, 138, "Built to learn — synthetic data, honest labels.", 30, INK, 900, "middle")
    s += T(W/2, 172, "Muhammad Ayan Ali · @Ayyano · Stress-Predict Dataset by Ayano", 16.5, MUT, 700, "middle", mono=True)
    s += cohort_field(W/2-108, 192, cols=9, rows=1, cell=15, gap=9)
    return svg(W, H, "Footer: built to learn, synthetic data, honest labels", s)

if __name__ == "__main__":
    write("docs/assets/branding/hero-dark.svg", hero(False))
    write("docs/assets/branding/hero-light.svg", hero(True))
    write("docs/assets/branding/hero-mobile-dark.svg", hero_mobile(False))
    write("docs/assets/branding/hero-mobile-light.svg", hero_mobile(True))
    write("docs/assets/diagrams/at-a-glance.svg", at_a_glance())
    write("docs/assets/diagrams/deliverables.svg", deliverables())
    write("docs/assets/diagrams/signals-anatomy.svg", signals())
    write("docs/assets/diagrams/notebook-journey.svg", notebook_journey())
    write("docs/assets/diagrams/app-journey.svg", app_journey())
    write("docs/assets/diagrams/architecture.svg", architecture())
    write("docs/assets/diagrams/data-flow.svg", data_flow())
    write("docs/assets/diagrams/dataset-schema.svg", schema())
    write("docs/assets/charts/dataset-composition.svg", composition())
    write("docs/assets/decorations/divider.svg", divider())
    write("docs/assets/decorations/footer.svg", footer())
    print("done")
