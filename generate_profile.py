"""Generate dark.svg for the GitHub profile: "CYBER-OPS COMMAND CENTER" hacker theme.

Usage:  python generate_profile.py [repo-dir]
Pure SVG + SMIL animation (no JS, no web fonts) so it renders inside GitHub's <img>.
"""
import math
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
W, H = 1180, 1120
FONT = "'Fira Code','JetBrains Mono',Consolas,'Courier New',monospace"
CYCLE = 15.0  # seconds for the symbol carousel

T = dict(
    bg="#020806", bar="#04140D", panel="#03100A", border="#0E3B2A", muted="#5A9C80",
    text="#D4FFE9", dots="#14523A", green="#00FF9C", cyan="#00E5FF", pink="#FF2BD6",
    red="#FF3B5C", yellow="#FFB000", purple="#B388FF", blue="#4DA3FF",
    hood="#062014", face="#010604",
)

ROWS = [
    ("Subject", "Yogeshwaran"),
    ("Role", "Cybersecurity Analyst"),
    ("Origin", "Chennai, Tamil Nadu, IN"),
    ("Education.UG", "B.Sc. Networking (Cloud Computing)"),
    ("Education.PG", "MCA (Cybersecurity & Forensics)"),
    ("Status", "Hunting Threats + Training Models"),
    ("Mission", "Securing systems with AI"),
    ("Sec.Focus", "SOC, VAPT, DFIR, Threat Intel"),
    ("Sec.Arsenal", "Nmap, Wireshark, Burp Suite, Metasploit"),
    ("Sec.Forensics", "Autopsy, Volatility, FTK Imager"),
    ("AI.Stack", "Python, Scikit-learn, TensorFlow"),
    ("AI.Focus", "ML Threat Detection, LLM Security"),
    ("Core.Lang", "Python, Bash, JavaScript"),
    ("Core.Frontend", "HTML, CSS"),
    ("Core.Backend", "Node.js, Flask"),
    ("Core.Database", "MongoDB, MySQL"),
    ("Core.Infra", "AWS, Cybersecurity, Linux"),
    ("ToolChain", "Kali Linux, VS Code, Git"),
    ("Grid.Portfolio", "project-frofolio.vercel.app"),
    ("Grid.LinkedIn", "yogeshwaran-tl-715517342"),
    ("Grid.GitHub", "yogeshwaran2912"),
]

CHIPS = ["SOC", "SIEM", "VAPT", "DFIR", "OSINT", "THREAT INTEL", "ML / AI", "CLOUD SEC"]

ROLES = ["CYBERSECURITY ANALYST", "THREAT HUNTER", "DIGITAL FORENSICS / DFIR", "AI-POWERED SECURITY"]

SKILLS = [("RECON/OSINT", 88, "green"), ("WEB VAPT", 82, "cyan"), ("DFIR", 85, "pink"),
          ("THREAT INTEL", 80, "yellow"), ("ML / AI-SEC", 76, "purple"), ("CLOUD SEC", 72, "blue")]

TERMINAL = [
    ("00:00:01", "$ ", "./recon.sh --scope lab.local --passive --osint", "prompt"),
    ("00:00:03", "[*] ", "OSINT sweep ................ 37 assets enumerated", "info"),
    ("00:00:05", "$ ", "nmap -sS -sV -T4 --script vuln 10.10.0.0/24", "prompt"),
    ("00:00:09", "[+] ", "1024 ports fingerprinted :: 3 high-risk services flagged", "info"),
    ("00:00:12", "[!] ", "Anomalous C2 beacon detected  →  ML anomaly score 0.97", "warn"),
    ("00:00:13", "[✓] ", "Host isolated · IOCs pushed to SIEM · case #SOC-2912 opened", "ok"),
    ("00:00:16", "$ ", "python3 forensic_ai.py --evidence disk.img --ai-triage", "prompt"),
    ("00:00:21", "[✓] ", "Timeline rebuilt · memory artefacts carved (Volatility) · DONE", "ai"),
]

TICKER = ("  ◆ SIGINT FEED ONLINE  ◆ 0xDEADBEEF  ◆ PAYLOAD SIGNATURES UPDATED  ◆ SIEM CORRELATION: 4,096 EPS  "
          "◆ ZERO-TRUST ENFORCED  ◆ HONEYPOT TRIPPED → ATTACKER FINGERPRINTED  ◆ YARA RULES SYNCED  "
          "◆ ML MODEL v3 :: 99.2% DETECTION  ◆ ALL SYSTEMS NOMINAL  ◆ HACK THE PLANET, ETHICALLY  ")


def mono(x, y, s, size=12, fill=None, extra="", anim=""):
    fill = fill or T["text"]
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" {extra}>{s}{anim}</text>'


def chamfer(x, y, w, h, c=12):
    return f"M{x+c},{y} L{x+w},{y} L{x+w},{y+h-c} L{x+w-c},{y+h} L{x},{y+h} L{x},{y+c} Z"


def frame(x, y, w, h, color, label=None, idx=None, c=12):
    p = [f'<path d="{chamfer(x, y, w, h, c)}" fill="{T["panel"]}" fill-opacity="0.92" stroke="{T["border"]}" stroke-width="1.2"/>',
         f'<path d="M{x},{y+c+18} L{x},{y+c} L{x+c},{y} L{x+c+40},{y}" fill="none" stroke="{color}" stroke-width="2"/>',
         f'<path d="M{x+w},{y+h-c-18} L{x+w},{y+h-c} L{x+w-c},{y+h} L{x+w-c-40},{y+h}" fill="none" stroke="{color}" stroke-width="2"/>']
    if label:
        tag = f'<tspan fill="{T["muted"]}">[{idx}]</tspan> ' if idx else ""
        p.append(f'<rect x="{x}" y="{y-17}" width="3" height="11" fill="{color}"/>')
        p.append(mono(x + 9, y - 7, f'{tag}<tspan fill="{color}">{label}</tspan>', 11, extra='letter-spacing="2" font-weight="700"'))
    return "\n".join(p)


def stage_anim(i, n, dur=CYCLE):
    a, b = i / n, (i + 1) / n
    f = 0.02
    kt = ";".join(f"{k:.4f}" for k in [0, a, min(a + f, b), max(b - f, a), b, 1])
    return (f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" '
            f'dur="{dur}s" repeatCount="indefinite"/>')


def defs():
    return f"""<defs>
<linearGradient id="neon" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{T['green']}"/><stop offset="0.55" stop-color="{T['cyan']}"/><stop offset="1" stop-color="{T['pink']}"/>
</linearGradient>
<linearGradient id="titleg" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{T['green']}"/><stop offset="0.7" stop-color="#7CFFD0"/><stop offset="1" stop-color="{T['cyan']}"/>
</linearGradient>
<linearGradient id="hackg" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{T['green']}"/><stop offset="1" stop-color="{T['cyan']}"/>
</linearGradient>
<linearGradient id="pyblue" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A9FD4"/><stop offset="1" stop-color="#306998"/></linearGradient>
<linearGradient id="pyyellow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE873"/><stop offset="1" stop-color="#FFD43B"/></linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{T['green']}" stop-opacity="0"/><stop offset="1" stop-color="{T['green']}" stop-opacity="0.35"/>
</linearGradient>
<linearGradient id="sweep" x1="0" y1="1" x2="1" y2="0">
  <stop offset="0" stop-color="{T['green']}" stop-opacity="0"/><stop offset="1" stop-color="{T['green']}" stop-opacity="0.55"/>
</linearGradient>
<linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{T['bg']}"/><stop offset="0.12" stop-color="{T['bg']}" stop-opacity="0"/>
  <stop offset="0.94" stop-color="{T['bg']}" stop-opacity="0"/><stop offset="1" stop-color="{T['bg']}"/>
</linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{T['green']}" stop-opacity="0.22"/><stop offset="1" stop-color="{T['green']}" stop-opacity="0"/></radialGradient>
<radialGradient id="vignette" cx="0.5" cy="0.45" r="0.75">
  <stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.55"/>
</radialGradient>
<pattern id="scanlines" width="4" height="3" patternUnits="userSpaceOnUse">
  <rect width="4" height="1" fill="#000" fill-opacity="0.35"/>
</pattern>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
  <path d="M28,0 L0,0 L0,28" fill="none" stroke="{T['green']}" stroke-opacity="0.05"/>
</pattern>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="neonglow" x="-20%" y="-50%" width="140%" height="200%">
  <feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="softglow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<clipPath id="mapclip"><path d="{chamfer(24, 58, 459, 518, 14)}"/></clipPath>
<clipPath id="slice1"><rect x="0" y="92" width="{W}" height="9"/></clipPath>
<clipPath id="slice2"><rect x="0" y="108" width="{W}" height="6"/></clipPath>
<clipPath id="tickclip"><rect x="24" y="1080" width="1124" height="26"/></clipPath>
<clipPath id="waveclip"><rect x="790" y="744" width="352" height="80"/></clipPath>
</defs>"""


# ---------- symbols (each drawn in a 200x200 box centred at 0,0) ----------
def sym_code(t):
    return f"""<text x="0" y="28" text-anchor="middle" font-family="{FONT}" font-size="96" font-weight="700" fill="url(#neon)">&lt;/&gt;</text>
<text x="0" y="78" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{t['muted']}">{{ code: "secure" }}</text>"""


def sym_python(t):
    blue = ("M0,-92 C-36,-92 -40,-76 -40,-64 L-40,-46 L2,-46 L2,-38 L-60,-38 "
            "C-80,-38 -92,-22 -92,2 C-92,26 -80,40 -60,40 L-46,40 L-46,18 "
            "C-46,2 -32,-10 -16,-10 L24,-10 C38,-10 46,-20 46,-32 L46,-64 C46,-80 34,-92 0,-92 Z")
    return f"""<path d="{blue}" fill="url(#pyblue)"/>
<circle cx="-22" cy="-70" r="7" fill="#fff"/>
<g transform="rotate(180)"><path d="{blue}" fill="url(#pyyellow)"/><circle cx="-22" cy="-70" r="7" fill="#fff"/></g>"""


def sym_hacker(t):
    return f"""<path d="M0,-96 C-50,-96 -70,-40 -70,0 C-70,30 -80,60 -96,96 L96,96 C80,60 70,30 70,0 C70,-40 50,-96 0,-96 Z" fill="{t['hood']}" stroke="url(#hackg)" stroke-width="3"/>
<path d="M0,-62 C-30,-62 -40,-30 -40,-4 C-40,30 -20,50 0,50 C20,50 40,30 40,-4 C40,-30 30,-62 0,-62 Z" fill="{t['face']}"/>
<path d="M-30,-8 L-8,-2 L-10,6 L-28,2 Z" fill="{t['green']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></path>
<path d="M30,-8 L8,-2 L10,6 L28,2 Z" fill="{t['green']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></path>
<path d="M-14,26 Q0,34 14,26" fill="none" stroke="{t['green']}" stroke-width="2.5" stroke-linecap="round"/>
<rect x="-62" y="56" width="124" height="40" rx="4" fill="{t['face']}" stroke="{t['cyan']}" stroke-width="2"/>
<text x="0" y="82" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{t['green']}">root@kali:~#</text>"""


def sym_shield(t):
    return f"""<path d="M0,-96 L76,-66 C76,6 50,62 0,94 C-50,62 -76,6 -76,-66 Z" fill="none" stroke="url(#neon)" stroke-width="5"/>
<path d="M0,-78 L60,-54 C60,4 40,48 0,76 C-40,48 -60,4 -60,-54 Z" fill="{t['cyan']}" fill-opacity="0.08"/>
<rect x="-28" y="-6" width="56" height="44" rx="6" fill="{t['yellow']}"/>
<path d="M-18,-6 L-18,-22 C-18,-46 18,-46 18,-22 L18,-6" fill="none" stroke="{t['yellow']}" stroke-width="7"/>
<circle cx="0" cy="12" r="6" fill="{t['face']}"/><rect x="-2.5" y="14" width="5" height="14" fill="{t['face']}"/>"""


def sym_ai(t):
    layers = [[-60, -20, 20, 60], [-75, -25, 25, 75], [-40, 0, 40]]
    xs = [-70, 0, 70]
    lines, nodes = [], []
    cols = [t["cyan"], t["purple"], t["pink"]]
    for li in range(len(layers) - 1):
        for y1 in layers[li]:
            for y2 in layers[li + 1]:
                lines.append(f'<line x1="{xs[li]}" y1="{y1}" x2="{xs[li+1]}" y2="{y2}"/>')
    k = 0
    for li, ys in enumerate(layers):
        for y in ys:
            k += 1
            nodes.append(f'<circle cx="{xs[li]}" cy="{y}" r="9" fill="{cols[li]}">'
                         f'<animate attributeName="r" values="7;10;7" dur="1.6s" begin="{k*0.15:.2f}s" repeatCount="indefinite"/></circle>')
    pins = []
    for p in range(-60, 61, 30):
        pins += [f'<line x1="{p}" y1="-96" x2="{p}" y2="-86"/>', f'<line x1="{p}" y1="86" x2="{p}" y2="96"/>',
                 f'<line x1="-96" y1="{p}" x2="-86" y2="{p}"/>', f'<line x1="86" y1="{p}" x2="96" y2="{p}"/>']
    return f"""<rect x="-86" y="-86" width="172" height="172" rx="14" fill="none" stroke="url(#neon)" stroke-width="3"/>
<g stroke="{t['purple']}" stroke-width="3">{''.join(pins)}</g>
<g stroke="{t['cyan']}" stroke-opacity="0.45" stroke-width="1.2">{''.join(lines)}</g>
{''.join(nodes)}"""


SYMBOLS = [
    (sym_code, "&lt;CODE/&gt; :: write.secure()", "cyan", "CODE"),
    (sym_python, "&gt;&gt;&gt; import python", "yellow", "PYTHON"),
    (sym_hacker, "$ whoami → ethical_hacker", "green", "HACKER"),
    (sym_shield, "[ CYBER.DEFENSE :: ARMED ]", "pink", "CYBER"),
    (sym_ai, "ai.neural_net.detect(threats)", "purple", "A.I."),
]


# ---------------------------------------------------------------- header
def titlebar():
    return "\n".join([
        f'<rect width="{W}" height="34" rx="10" fill="{T["bar"]}"/><rect y="17" width="{W}" height="17" fill="{T["bar"]}"/>',
        f'<line x1="0" y1="34" x2="{W}" y2="34" stroke="{T["border"]}"/>',
        '<circle cx="20" cy="17" r="5.5" fill="#FF3B5C"/><circle cx="38" cy="17" r="5.5" fill="#FFB000"/><circle cx="56" cy="17" r="5.5" fill="#00FF9C"/>',
        mono(560, 21, f'<tspan fill="{T["green"]}">root@yogeshwaran</tspan>:<tspan fill="{T["cyan"]}">~/ops</tspan># '
             f'./command_center --mode=stealth --ai --live', 12, T["muted"], 'text-anchor="middle"'),
        mono(1160, 21, f'TLS1.3 · AES-256-GCM · TOR <tspan fill="{T["green"]}">●</tspan>', 10, T["muted"], 'text-anchor="end"'),
    ])


def hero():
    p = []
    boot = "&gt; boot :: neural-sec kernel 6.6 [OK]  ·  identity module loaded  ·  clearance: ROOT"
    p.append(f'<clipPath id="bootclip"><rect x="24" y="44" height="18" width="0">'
             f'<animate attributeName="width" values="0;520" dur="2.2s" fill="freeze"/></rect></clipPath>')
    p.append(mono(24, 58, boot, 10, T["muted"], 'clip-path="url(#bootclip)"'))

    # glitch title: chromatic split + slice jitter
    name, x, y, fs = "YOGESHWARAN", 24, 118, 56
    attrs = f'font-family="{FONT}" font-size="{fs}" font-weight="800" letter-spacing="7"'
    kt = "0;0.40;0.41;0.43;0.45;0.80;0.81;0.83;0.85;1"

    def jitter(vals):
        return (f'<animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{kt}" '
                f'dur="5s" calcMode="discrete" repeatCount="indefinite"/>')

    p.append(f'<text x="{x}" y="{y}" {attrs} fill="{T["pink"]}" opacity="0.75" style="mix-blend-mode:screen">{name}'
             + jitter("-2,0;-2,0;-7,1;-2,0;-2,0;-2,0;4,-1;-2,0;-2,0;-2,0") + "</text>")
    p.append(f'<text x="{x}" y="{y}" {attrs} fill="{T["cyan"]}" opacity="0.75" style="mix-blend-mode:screen">{name}'
             + jitter("2,0;2,0;6,-1;2,0;2,0;2,0;-5,1;2,0;2,0;2,0") + "</text>")
    p.append(f'<text x="{x}" y="{y}" {attrs} fill="url(#titleg)" filter="url(#neonglow)">{name}</text>')
    for cid, vals in (("slice1", "0,0;0,0;14,0;-9,0;0,0;0,0;0,0;0,0;0,0;0,0"),
                      ("slice2", "0,0;0,0;0,0;0,0;0,0;0,0;-16,0;11,0;0,0;0,0")):
        p.append(f'<g clip-path="url(#{cid})"><text x="{x}" y="{y}" {attrs} fill="{T["text"]}">{name}{jitter(vals)}</text></g>')
    p.append(f'<rect x="446" y="76" width="22" height="44" fill="{T["green"]}" filter="url(#softglow)">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')

    # cycling role
    p.append(mono(24, 146, "role://", 13, T["muted"], 'font-weight="700"'))
    cols = ["green", "cyan", "pink", "purple"]
    for i, r in enumerate(ROLES):
        p.append(mono(84, 146, f'[ {escape(r)} ]', 13, T[cols[i]], 'font-weight="700" letter-spacing="1.5" opacity="0"',
                      stage_anim(i, len(ROLES), 12.0)))

    # status block
    sx = 560
    p.append(f'<line x1="{sx-22}" y1="50" x2="{sx-22}" y2="150" stroke="{T["border"]}"/>')
    rows = [("THREAT.LEVEL", None), ("FIREWALL", ("ACTIVE · IDS/IPS ARMED", "green")),
            ("UPLINK", ("ENCRYPTED // WIREGUARD", "cyan")), ("NODE", ("CHN-IN-01 · 13.08°N 80.27°E", "yellow"))]
    for i, (k, v) in enumerate(rows):
        yy = 66 + i * 24
        p.append(mono(sx, yy, k, 11, T["muted"], 'letter-spacing="1.5"'))
        if v:
            p.append(mono(sx + 120, yy, escape(v[0]), 12, T[v[1]], 'font-weight="700"'))
            continue
        for s in range(12):
            c = T["green"] if s < 6 else (T["yellow"] if s < 9 else T["red"])
            k0 = s / 12 * 0.5
            p.append(f'<rect x="{sx+120+s*11}" y="{yy-10}" width="8" height="11" fill="{c}" opacity="0.15">'
                     f'<animate attributeName="opacity" values="0.15;0.15;1;1;0.15" keyTimes="0;{k0:.3f};{k0+0.02:.3f};0.85;1" dur="4s" repeatCount="indefinite"/></rect>')
        for lab, c, a, b in (("LOW", "green", 0, 0.25), ("ELEVATED", "yellow", 0.25, 0.375), ("CRITICAL", "red", 0.375, 0.85)):
            vals, kts = ("1;0", f"0;{b}") if a == 0 else ("0;1;0", f"0;{a};{b}")
            p.append(mono(sx + 260, yy, lab, 11, T[c], 'font-weight="700" opacity="0"',
                          f'<animate attributeName="opacity" values="{vals}" keyTimes="{kts}" dur="4s" calcMode="discrete" repeatCount="indefinite"/>'))
    p.append(mono(sx + 340, 66, "PING", 11, T["muted"], 'letter-spacing="1.5"'))
    for i, v in enumerate(["12ms", "9ms", "14ms", "11ms"]):
        p.append(mono(sx + 384, 66, v, 12, T["green"], 'font-weight="700" opacity="0"', stage_anim(i, 4, 4.0)))
    p.append(radar(1092, 96, 48))
    return "\n".join(p)


def radar(cx, cy, r):
    rnd = random.Random(7)
    p = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{T["panel"]}" stroke="{T["green"]}" stroke-opacity="0.6"/>']
    for k in (0.33, 0.66):
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.1f}" fill="none" stroke="{T["green"]}" stroke-opacity="0.25"/>')
    p.append(f'<g stroke="{T["green"]}" stroke-opacity="0.25"><line x1="{cx-r}" y1="{cy}" x2="{cx+r}" y2="{cy}"/>'
             f'<line x1="{cx}" y1="{cy-r}" x2="{cx}" y2="{cy+r}"/></g>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r+5}" fill="none" stroke="{T["cyan"]}" stroke-opacity="0.6" stroke-dasharray="2 6">'
             f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="-360 {cx} {cy}" dur="30s" repeatCount="indefinite"/></circle>')
    # sweep: trailing wedge behind the leading line (leading edge points up at rotation 0)
    a = math.radians(50)
    p.append(f'<g><path d="M{cx},{cy} L{cx-r*math.sin(a):.1f},{cy-r*math.cos(a):.1f} A{r},{r} 0 0,1 {cx},{cy-r} Z" fill="url(#sweep)"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r}" stroke="{T["green"]}" stroke-width="1.5"/>'
             f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="4s" repeatCount="indefinite"/></g>')
    for i in range(6):
        ang = rnd.uniform(0, 360)
        d = rnd.uniform(0.25, 0.9) * r
        bx = cx + d * math.sin(math.radians(ang))
        by = cy - d * math.cos(math.radians(ang))
        col = T["red"] if i == 0 else T["green"]
        p.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="2.6" fill="{col}" opacity="0" filter="url(#softglow)">'
                 f'<animate attributeName="opacity" values="1;0" dur="4s" begin="{ang/360*4:.2f}s" repeatCount="indefinite"/></circle>')
    p.append(mono(cx, cy + r + 18, "THREAT.RADAR", 9, T["muted"], 'text-anchor="middle" letter-spacing="2"'))
    return "\n".join(p)


# ---------------------------------------------------------------- portrait panel
def matrix_rain(rnd):
    chars = "01アイウエオカキクケコ{}<>#$%&λΣ01ABCDEF"
    out = [f'<g clip-path="url(#mapclip)" font-family="{FONT}" font-size="12" fill="{T["green"]}" opacity="0.2">']
    for x in range(32, 400, 17):
        n = rnd.randint(14, 26)
        spans = "".join(f'<tspan x="{x}" dy="14">{escape(rnd.choice(chars))}</tspan>' for _ in range(n))
        dur = rnd.uniform(5, 11)
        begin = -rnd.uniform(0, dur)
        out.append(f'<text y="0">{spans}<animateTransform attributeName="transform" type="translate" '
                   f'values="0,{-n*14};0,600" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></text>')
    out.append("</g>")
    return "".join(out)


def load_man():
    """Original dot-matrix portrait animation, recoloured to the hacker palette."""
    s = (OUT / "assets" / "man_dark.svg").read_text(encoding="utf-8")
    s = s[s.index("-->") + 3:s.rindex("</svg>")]
    return s.replace("#A78BFA", T["green"]).replace("#10B981", T["cyan"])


def visual_map(rnd):
    n = len(SYMBOLS)
    p = [frame(24, 58, 459, 518, T["green"], "BIOMETRIC.SCAN", "01", 14),
         f'<rect x="24" y="58" width="459" height="518" fill="url(#grid)" clip-path="url(#mapclip)"/>',
         matrix_rain(rnd),
         f'<circle cx="235" cy="315" r="200" fill="url(#glow)"/>',
         load_man()]
    for i, (fn, label, col, _) in enumerate(SYMBOLS):
        p.append(mono(200, 51, f"// {label}", 11, T[col], 'font-weight="600" opacity="0"', stage_anim(i, n)))
    # face-lock reticle
    fx, fy = 250, 205
    p.append(f'<g fill="none" stroke="{T["green"]}" opacity="0.85">'
             f'<circle cx="{fx}" cy="{fy}" r="74" stroke-width="1.5" stroke-dasharray="30 10 4 10">'
             f'<animateTransform attributeName="transform" type="rotate" from="0 {fx} {fy}" to="360 {fx} {fy}" dur="12s" repeatCount="indefinite"/></circle>'
             f'<circle cx="{fx}" cy="{fy}" r="88" stroke="{T["cyan"]}" stroke-width="1" stroke-dasharray="2 5" stroke-opacity="0.7">'
             f'<animateTransform attributeName="transform" type="rotate" from="360 {fx} {fy}" to="0 {fx} {fy}" dur="20s" repeatCount="indefinite"/></circle>'
             f'<path d="M{fx-100},{fy} h18 M{fx+82},{fy} h18 M{fx},{fy-100} v18 M{fx},{fy+82} v18" stroke-width="2"/>'
             f'<animate attributeName="opacity" values="0.85;0.4;0.85" dur="2.4s" repeatCount="indefinite"/></g>')
    p.append(f'<rect x="36" y="70" width="186" height="18" fill="{T["bg"]}" fill-opacity="0.85" stroke="{T["green"]}" stroke-width="0.8"/>'
             + mono(44, 83, "◉ TARGET LOCK :: 99.7% MATCH", 10, T["green"], 'font-weight="700"',
                    '<animate attributeName="opacity" values="1;0.3;1" dur="1.2s" repeatCount="indefinite"/>')
             + mono(40, 548, "BIO-HASH 0x7F3A·C21E·9B04·2912", 10, T["muted"], 'font-weight="700"'))
    # symbol column
    for i, (fn, label, col, nm) in enumerate(SYMBOLS):
        cy = 116 + i * 96
        a, b = i / n, (i + 1) / n
        kt = f"0;{a:.4f};{a+0.02:.4f};{b-0.02:.4f};{b:.4f};1"
        p.append(f'<g opacity="0.4"><animate attributeName="opacity" values="0.4;0.4;1;1;0.4;0.4" keyTimes="{kt}" dur="{CYCLE}s" repeatCount="indefinite"/>'
                 f'<path d="{chamfer(410, cy-32, 64, 64, 10)}" fill="{T["panel"]}" fill-opacity="0.9" stroke="{T[col]}" stroke-width="1.5"/>'
                 f'<g transform="translate(442,{cy}) scale(0.27)">{fn(T)}</g>'
                 f'<text x="442" y="{cy+46}" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="700" letter-spacing="1" fill="{T[col]}">{nm}</text></g>'
                 f'<path d="{chamfer(406, cy-36, 72, 72, 12)}" fill="none" stroke="{T[col]}" stroke-width="2" filter="url(#blur)" opacity="0">{stage_anim(i, n)}</path>')
    for i, (g, x, c) in enumerate([("{ }", 280, "yellow"), ("&gt;_", 312, "green"), ("#!", 340, "pink"), ("0x1F", 374, "cyan")]):
        p.append(mono(x, 548, g, 12, T[c], 'text-anchor="middle" font-weight="700"',
                      f'<animate attributeName="opacity" values="0.3;0.9;0.3" dur="{2+i%3}s" repeatCount="indefinite"/>'))
    p.append(f'<g clip-path="url(#mapclip)"><rect x="24" y="0" width="459" height="40" fill="url(#scan)">'
             f'<animate attributeName="y" values="20;576" dur="3.5s" repeatCount="indefinite"/></rect>'
             f'<rect x="24" y="0" width="459" height="1.5" fill="{T["green"]}" opacity="0.8">'
             f'<animate attributeName="y" values="60;616" dur="3.5s" repeatCount="indefinite"/></rect></g>')
    return '<g transform="translate(0,122)">\n' + "\n".join(p) + "\n</g>"


# ---------------------------------------------------------------- dossier
def row_color(label):
    if label.startswith("Sec."):
        return T["pink"]
    if label.startswith("AI."):
        return T["purple"]
    if label.startswith("Core.") or label == "ToolChain":
        return T["green"]
    if label.startswith("Grid."):
        return T["yellow"]
    return T["cyan"]


def dossier():
    x0, x1, top = 503, 1156, 180
    p = [frame(x0, top, x1 - x0, 518, T["cyan"], "DOSSIER // CLASSIFIED", "02", 14),
         mono(x0 + 18, top + 28, f'SUBJECT.FILE <tspan fill="{T["green"]}">[ACCESS GRANTED]</tspan>', 12, T["cyan"],
              'font-weight="700" letter-spacing="1.5"'),
         f'<circle cx="{x1-182}" cy="{top+24}" r="4" fill="{T["red"]}"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>',
         mono(x1 - 172, top + 28, "LIVE", 11, T["red"], 'font-weight="700" letter-spacing="1.5"'),
         f'<path d="{chamfer(x1-136, top+12, 118, 22, 6)}" fill="none" stroke="{T["cyan"]}"/>',
         mono(x1 - 77, top + 27, "@yogeshwaran2912", 10, T["cyan"], 'text-anchor="middle"'),
         f'<line x1="{x0+18}" y1="{top+42}" x2="{x1-18}" y2="{top+42}" stroke="{T["border"]}"/>']
    lx, rx = x0 + 18, x1 - 18
    cw = 7.8
    y = top + 64
    p.append(f'<rect x="{lx-6}" y="{y-14}" width="{rx-lx+12}" height="18" fill="{T["green"]}" opacity="0.07">'
             f'<animate attributeName="y" values="{y-14};{y-14+20*(len(ROWS)-1)}" dur="8s" repeatCount="indefinite"/></rect>')
    for i, (label, value) in enumerate(ROWS):
        col = row_color(label)
        if "." in label:
            pre, rest = label.split(".", 1)
            lab = f'<tspan fill="{col}">{pre}.</tspan><tspan fill="{T["text"]}">{escape(rest)}</tspan>'
        else:
            lab = f'<tspan fill="{T["text"]}">{escape(label)}</tspan>'
        xa = lx + len(label) * cw + 8
        xb = rx - len(value) * cw - 8
        begin = 0.8 + i * 0.11
        vw = len(value) * cw + 4
        p.append(f'<text x="{lx}" y="{y}" font-family="{FONT}" font-size="13">{lab}</text>'
                 f'<line x1="{xa:.0f}" y1="{y-4}" x2="{xb:.0f}" y2="{y-4}" stroke="{T["dots"]}" stroke-dasharray="1.5 4"/>'
                 f'<text x="{rx}" y="{y}" text-anchor="end" font-family="{FONT}" font-size="13" fill="{col}">{escape(value)}</text>'
                 # redaction bar that "decrypts" away on load
                 f'<rect x="{rx-vw:.0f}" y="{y-12}" width="{vw:.0f}" height="15" fill="{col}">'
                 f'<animate attributeName="x" from="{rx-vw:.0f}" to="{rx+2}" begin="{begin:.2f}s" dur="0.45s" fill="freeze"/>'
                 f'<animate attributeName="width" from="{vw:.0f}" to="0" begin="{begin:.2f}s" dur="0.45s" fill="freeze"/></rect>')
        y += 20
    x, y = lx, top + 498
    palette = ["green", "cyan", "pink", "yellow", "purple", "red", "blue", "green"]
    for i, c in enumerate(CHIPS):
        w = len(c) * 7.2 + 20
        col = T[palette[i % len(palette)]]
        p.append(f'<path d="{chamfer(x, y-15, w, 21, 6)}" fill="{col}" fill-opacity="0.1" stroke="{col}"/>'
                 f'<text x="{x+w/2:.0f}" y="{y}" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{col}">{c}</text>')
        x += w + 7
    return "\n".join(p)


# ---------------------------------------------------------------- widgets band
def skills_widget(x, y, w, h):
    p = [frame(x, y, w, h, T["pink"], "EXPLOIT.MODULES", "03")]
    for i, (name, pct, c) in enumerate(SKILLS):
        yy = y + 26 + i * 20
        p.append(mono(x + 14, yy, name, 11, T["text"], 'font-weight="700"'))
        on = round(pct / 100 * 20)
        for s in range(20):
            rx = f"{x+118+s*9.5:.1f}"
            if s < on:
                b = 0.6 + i * 0.25 + s * 0.04
                p.append(f'<rect x="{rx}" y="{yy-10}" width="7" height="12" fill="{T[c]}" opacity="0.12">'
                         f'<animate attributeName="opacity" to="1" begin="{b:.2f}s" dur="0.05s" fill="freeze"/></rect>')
            else:
                p.append(f'<rect x="{rx}" y="{yy-10}" width="7" height="12" fill="{T[c]}" opacity="0.12"/>')
        p.append(mono(x + w - 14, yy, f"{pct}%", 11, T[c], 'text-anchor="end" font-weight="700"'))
    return "\n".join(p)


def topology_widget(x, y, w, h):
    p = [frame(x, y, w, h, T["cyan"], "NET.TOPOLOGY", "04")]
    cx, cy = x + w / 2, y + h / 2 + 4
    nodes = {"FW": (x + 60, y + 32), "WEB": (x + 60, y + h - 30), "DB": (x + w - 60, y + 32),
             "DMZ": (x + w - 60, y + h - 34), "IDS": (cx, y + 22), "VPN": (cx, y + h - 16)}
    edges = [(k, "SOC") for k in nodes] + [("FW", "WEB"), ("DB", "DMZ")]
    allp = dict(nodes, SOC=(cx, cy))
    for i, (a, b) in enumerate(edges):
        (ax, ay), (bx, by) = allp[a], allp[b]
        d = f"M{ax:.1f},{ay:.1f} L{bx:.1f},{by:.1f}"
        p.append(f'<path d="{d}" stroke="{T["cyan"]}" stroke-opacity="0.3" stroke-dasharray="3 3"/>')
        col = T["green"] if i % 2 else T["cyan"]
        p.append(f'<circle r="2.5" fill="{col}" filter="url(#softglow)"><animateMotion path="{d}" dur="{1.6+i*0.27:.2f}s" '
                 f'begin="{i*0.3:.1f}s" repeatCount="indefinite"/></circle>')
    for k, (nx, ny) in nodes.items():
        if k == "DMZ":
            p.append(f'<rect x="{nx-7}" y="{ny-7}" width="14" height="14" fill="{T["panel"]}" stroke="{T["green"]}" stroke-width="1.5" transform="rotate(45 {nx} {ny})">'
                     f'<animate attributeName="stroke" values="{T["green"]};{T["red"]};{T["green"]}" keyTimes="0;0.3;0.55" dur="6s" calcMode="discrete" repeatCount="indefinite"/></rect>'
                     f'<circle cx="{nx}" cy="{ny}" r="10" fill="none" stroke="{T["red"]}" opacity="0">'
                     f'<animate attributeName="r" values="8;22" dur="0.8s" repeatCount="indefinite"/>'
                     f'<animate attributeName="opacity" values="0;0.9;0" keyTimes="0;0.3;0.55" dur="6s" calcMode="discrete" repeatCount="indefinite"/></circle>')
            p.append(mono(nx + 14, ny + 4, "BREACH!", 9, T["red"], 'font-weight="700" opacity="0"',
                          '<animate attributeName="opacity" values="0;1;0" keyTimes="0;0.3;0.55" dur="6s" calcMode="discrete" repeatCount="indefinite"/>'))
            p.append(mono(nx + 14, ny + 4, "SAFE", 9, T["green"], 'font-weight="700"',
                          '<animate attributeName="opacity" values="1;0;1" keyTimes="0;0.3;0.55" dur="6s" calcMode="discrete" repeatCount="indefinite"/>'))
        else:
            p.append(f'<rect x="{nx-6}" y="{ny-6}" width="12" height="12" fill="{T["panel"]}" stroke="{T["cyan"]}" stroke-width="1.5" transform="rotate(45 {nx} {ny})"/>')
            if nx < cx:
                lx, anchor = nx - 14, "end"
            elif nx > cx:
                lx, anchor = nx + 14, "start"
            else:
                lx, anchor = nx + 14, "start"
            p.append(mono(lx, ny + 3, k, 9, T["muted"], f'text-anchor="{anchor}" font-weight="700"'))
    p.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{T["panel"]}" stroke="{T["green"]}" stroke-width="2" filter="url(#softglow)"/>'
             f'<circle cx="{cx}" cy="{cy}" r="16" fill="none" stroke="{T["green"]}"><animate attributeName="r" values="16;30" dur="2s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0.8;0" dur="2s" repeatCount="indefinite"/></circle>'
             + mono(cx, cy + 4, "SOC", 10, T["green"], 'text-anchor="middle" font-weight="800"'))
    return "\n".join(p)


def traffic_widget(x, y, w, h, rnd):
    p = [frame(x, y, w, h, T["yellow"], "PACKET.TRAFFIC", "05")]
    period, base, amp = 352, y + 50, 24
    seq = [rnd.uniform(-1, 1) for _ in range(44)]
    pts = []
    for rep in range(3):
        for j, v in enumerate(seq):
            px = x + 6 + rep * period + j * period / 44
            k = 1.7 if j % 11 == 0 else 0.6
            pts.append(f"{px:.1f},{base + v * amp * k:.1f}")
    p.append(f'<g clip-path="url(#waveclip)"><g>'
             f'<polyline points="{" ".join(pts)}" fill="none" stroke="{T["green"]}" stroke-width="1.6" filter="url(#softglow)"/>'
             f'<animateTransform attributeName="transform" type="translate" values="0,0;-{period},0" dur="4s" repeatCount="indefinite"/></g></g>')
    p.append(f'<line x1="{x+6}" y1="{base}" x2="{x+w-6}" y2="{base}" stroke="{T["green"]}" stroke-opacity="0.15"/>')
    for j in range(34):
        bx = x + 14 + j * 10
        hs = [rnd.uniform(3, 26) for _ in range(5)]
        hs.append(hs[0])
        d = f"{rnd.uniform(1.2, 2.2):.2f}s"
        c = T["yellow"] if j % 7 == 0 else T["cyan"]
        p.append(f'<rect x="{bx}" y="{y+h-12-hs[0]:.0f}" width="6" height="{hs[0]:.0f}" fill="{c}" opacity="0.75">'
                 f'<animate attributeName="height" values="{";".join(f"{v:.0f}" for v in hs)}" dur="{d}" repeatCount="indefinite"/>'
                 f'<animate attributeName="y" values="{";".join(f"{y+h-12-v:.0f}" for v in hs)}" dur="{d}" repeatCount="indefinite"/></rect>')
    p.append(mono(x + w - 14, y + 18, f'RX <tspan fill="{T["green"]}">1.21 Gb/s</tspan>  TX <tspan fill="{T["cyan"]}">640 Mb/s</tspan>',
                  10, T["muted"], 'text-anchor="end" font-weight="700"'))
    return "\n".join(p)


# ---------------------------------------------------------------- terminal + ticker
def terminal():
    top = 910
    colors = {"prompt": T["cyan"], "info": T["blue"], "ok": T["green"], "ai": T["purple"], "warn": T["yellow"]}
    p = [frame(24, top, 1124, 160, T["purple"], f'SECURITY.LOG <tspan fill="{T["muted"]}">// soc-ai@yogeshwaran:~/incident</tspan>', "06")]
    dur = 16.0
    for i, (ts, pre, txt, kind) in enumerate(TERMINAL):
        y = top + 26 + i * 18
        start = 0.4 + i * 1.3
        s, e = start / dur, (start + 0.9) / dur
        width = (len(ts) + 3 + len(pre) + len(txt)) * 7.8 + 14
        anim = f'values="0;0;{width:.0f};{width:.0f};0" keyTimes="0;{s:.4f};{e:.4f};0.97;1" dur="{dur}s" repeatCount="indefinite"'
        p.append(f'<clipPath id="tl{i}"><rect x="40" y="{y-14}" height="18" width="0"><animate attributeName="width" {anim}/></rect></clipPath>'
                 f'<text x="40" y="{y}" clip-path="url(#tl{i})" font-family="{FONT}" font-size="13" xml:space="preserve">'
                 f'<tspan fill="{T["muted"]}">[{ts}] </tspan>'
                 f'<tspan fill="{colors[kind]}" font-weight="700">{escape(pre)}</tspan><tspan fill="{T["text"]}">{escape(txt)}</tspan></text>')
        if kind == "warn":
            p.append(f'<rect x="32" y="{y-13}" width="3" height="16" fill="{T["red"]}" opacity="0">'
                     f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{s:.4f};{e:.4f};0.97;1" dur="{dur}s" repeatCount="indefinite"/></rect>')
    p.append(f'<rect x="1124" y="{top+12}" width="9" height="15" fill="{T["green"]}"><animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    return "\n".join(p)


def ticker():
    L = len(TICKER) * 7.22
    txt = escape(TICKER)
    return (f'<rect x="24" y="1080" width="1124" height="26" fill="{T["green"]}" fill-opacity="0.06" stroke="{T["border"]}"/>'
            f'<g clip-path="url(#tickclip)"><g>'
            f'<text x="120" y="1097" font-family="{FONT}" font-size="12" font-weight="700" fill="{T["green"]}" xml:space="preserve">{txt}{txt}{txt}</text>'
            f'<animateTransform attributeName="transform" type="translate" values="0,0;-{L:.1f},0" dur="40s" repeatCount="indefinite"/></g></g>'
            f'<rect x="24" y="1080" width="1124" height="26" fill="url(#fadeL)"/>'
            f'<path d="M24,1080 H118 L110,1106 H24 Z" fill="{T["red"]}"/>'
            + mono(66, 1097, "● LIVE FEED", 11, T["bg"], 'text-anchor="middle" font-weight="800"'))


def overlays(rnd):
    p = [f'<rect width="{W}" height="{H}" rx="10" fill="url(#scanlines)"/>',
         f'<rect width="{W}" height="{H}" rx="10" fill="url(#vignette)"/>',
         f'<rect x="0" y="0" width="{W}" height="120" fill="url(#scan)" opacity="0.18">'
         f'<animate attributeName="y" values="-120;{H}" dur="9s" repeatCount="indefinite"/></rect>']
    for _ in range(8):  # random glitch slices
        gy, gx = rnd.uniform(40, H - 40), rnd.uniform(0, W - 300)
        gw, gh = rnd.uniform(120, 520), rnd.uniform(2, 7)
        c = rnd.choice([T["cyan"], T["pink"], T["green"]])
        k = rnd.uniform(0.05, 0.9)
        p.append(f'<rect x="{gx:.0f}" y="{gy:.0f}" width="{gw:.0f}" height="{gh:.1f}" fill="{c}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0.55;0" keyTimes="0;{k:.3f};{k+0.01:.3f}" dur="{rnd.uniform(5, 9):.1f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    p.append(f'<rect width="{W}" height="{H}" rx="10" fill="#000" opacity="0">'  # CRT flicker
             f'<animate attributeName="opacity" values="0;0.12;0;0.06;0" keyTimes="0;0.6;0.61;0.63;0.64" dur="7s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    return "\n".join(p)


def build():
    rnd = random.Random(2912)
    parts = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
             defs(),
             f'<rect width="{W}" height="{H}" rx="10" fill="{T["bg"]}"/>',
             f'<rect width="{W}" height="{H}" rx="10" fill="url(#grid)"/>',
             titlebar(),
             hero(),
             visual_map(rnd),
             dossier(),
             skills_widget(24, 736, 364, 140),
             topology_widget(404, 736, 364, 140),
             traffic_widget(784, 736, 364, 140, rnd),
             terminal(),
             ticker(),
             overlays(rnd),
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="url(#neon)" stroke-opacity="0.8"/>',
             "</svg>"]
    (OUT / "dark.svg").write_text("\n".join(parts), encoding="utf-8")


build()
print("ok")
