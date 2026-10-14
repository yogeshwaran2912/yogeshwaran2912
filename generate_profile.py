"""Generate dark.svg / light.svg for the GitHub profile (cyber + AI theme)."""
import random
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(sys.argv[1])
W, H = 1180, 776
FONT = "'Fira Code','JetBrains Mono',Consolas,'Courier New',monospace"
CYCLE = 15.0  # seconds for the symbol carousel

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

TERMINAL = [
    ("$ ", "sudo nmap -sV --script vuln 10.0.0.0/24", "prompt"),
    ("[+] ", "Recon complete ............ 1024 ports fingerprinted", "info"),
    ("[✓] ", "Firewall rules ............ HARDENED", "ok"),
    ("[✓] ", "IDS / IPS ................. MONITORING", "ok"),
    ("[✓] ", "AI threat-model ........... LOADED (anomaly detection)", "ai"),
    ("[!] ", "Suspicious beacon detected → isolated & logged to SIEM", "warn"),
    ("$ ", "python3 forensic_analyzer.py --evidence disk.img --ai-triage", "prompt"),
]

THEMES = {
    "dark": dict(
        bg="#060B18", bar="#0B1226", border="#1E293B", panel="#081022", muted="#64748B",
        text="#E2E8F0", dots="#334155", cyan="#22D3EE", green="#39FF88", purple="#A78BFA",
        pink="#F472B6", yellow="#FBBF24", red="#F87171", blue="#60A5FA", rain="#39FF88",
        rain_op="0.22", term_bg="#030712", hood="#0F172A", face="#020617",
    ),
    "light": dict(
        bg="#F8FAFC", bar="#E2E8F0", border="#CBD5E1", panel="#FFFFFF", muted="#64748B",
        text="#0F172A", dots="#CBD5E1", cyan="#0891B2", green="#059669", purple="#7C3AED",
        pink="#DB2777", yellow="#B45309", red="#DC2626", blue="#2563EB", rain="#059669",
        rain_op="0.16", term_bg="#0F172A", hood="#1E293B", face="#020617",
    ),
}


def row_color(t, label):
    if label.startswith("Sec."):
        return t["pink"]
    if label.startswith("AI."):
        return t["purple"]
    if label.startswith("Core.") or label == "ToolChain":
        return t["green"]
    if label.startswith("Grid."):
        return t["yellow"]
    return t["cyan"]


def stage_anim(i, n, dur=CYCLE):
    a, b = i / n, (i + 1) / n
    f = 0.025
    kt = [0, a, min(a + f, b), max(b - f, a), b, 1]
    kt = ";".join(f"{k:.4f}" for k in kt)
    return (f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" '
            f'dur="{dur}s" repeatCount="indefinite"/>')


def gradients(t):
    return f"""<defs>
<linearGradient id="neon" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{t['cyan']}"/><stop offset="0.5" stop-color="{t['purple']}"/><stop offset="1" stop-color="{t['pink']}"/>
</linearGradient>
<linearGradient id="hackg" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{t['green']}"/><stop offset="1" stop-color="{t['cyan']}"/>
</linearGradient>
<linearGradient id="pyblue" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A9FD4"/><stop offset="1" stop-color="#306998"/></linearGradient>
<linearGradient id="pyyellow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE873"/><stop offset="1" stop-color="#FFD43B"/></linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{t['cyan']}" stop-opacity="0"/><stop offset="1" stop-color="{t['cyan']}" stop-opacity="0.35"/>
</linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{t['purple']}" stop-opacity="0.35"/><stop offset="1" stop-color="{t['purple']}" stop-opacity="0"/></radialGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<clipPath id="mapclip"><rect x="24" y="58" width="459" height="518" rx="4"/></clipPath>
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
    (sym_code, "&lt;CODE/&gt; :: write.secure()", "cyan"),
    (sym_python, ">>> import python", "yellow"),
    (sym_hacker, "$ whoami → ethical_hacker", "green"),
    (sym_shield, "[ CYBER.DEFENSE :: ARMED ]", "pink"),
    (sym_ai, "ai.neural_net.detect(threats)", "purple"),
]


def matrix_rain(t, rnd):
    chars = "01アイウエオカキクケコ{}<>#$%&λΣ01ABCDEF"
    out = [f'<g clip-path="url(#mapclip)" font-family="{FONT}" font-size="12" fill="{t["rain"]}" opacity="{t["rain_op"]}">']
    for x in range(32, 400, 17):
        n = rnd.randint(14, 26)
        spans = "".join(f'<tspan x="{x}" dy="14">{escape(rnd.choice(chars))}</tspan>' for _ in range(n))
        dur = rnd.uniform(5, 11)
        begin = -rnd.uniform(0, dur)
        out.append(f'<text y="0">{spans}<animateTransform attributeName="transform" type="translate" '
                   f'values="0,{-n*14};0,600" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></text>')
    out.append("</g>")
    return "".join(out)


def load_man(name):
    """Original portrait animation (dot-matrix man), kept as-is from assets/man_<theme>.svg."""
    s = (OUT / "assets" / f"man_{name}.svg").read_text(encoding="utf-8")
    a = s.index("-->") + 3
    return s[a:s.rindex("</svg>")]


def visual_map(t, rnd, name):
    n = len(SYMBOLS)
    p = [f'<rect x="24" y="58" width="459" height="518" rx="4" fill="{t["panel"]}" stroke="{t["cyan"]}" stroke-width="1"/>',
         f'<text x="24" y="50" font-family="{FONT}" font-size="11" letter-spacing="2" fill="{t["cyan"]}">VISUAL.MAP</text>',
         matrix_rain(t, rnd),
         f'<circle cx="235" cy="315" r="200" fill="url(#glow)"/>',
         load_man(name)]
    # cycling caption next to the panel title
    for i, (fn, label, col) in enumerate(SYMBOLS):
        p.append(f'<text x="130" y="50" font-family="{FONT}" font-size="11" font-weight="600" fill="{t[col]}" opacity="0">'
                 f'{stage_anim(i, n)}// {label}</text>')
    # corner brackets
    for (x, y, dx, dy) in [(32, 66, 1, 1), (475, 66, -1, 1), (32, 568, 1, -1), (475, 568, -1, -1)]:
        p.append(f'<path d="M{x},{y+16*dy} L{x},{y} L{x+16*dx},{y}" fill="none" stroke="{t["pink"]}" stroke-width="2"/>')
    # symbol column: code / python / hacker / shield / ai — each lights up in turn
    names = ["CODE", "PYTHON", "HACKER", "CYBER", "A.I."]
    for i, (fn, label, col) in enumerate(SYMBOLS):
        cy = 116 + i * 96
        a, b = i / n, (i + 1) / n
        kt = f"0;{a:.4f};{a+0.02:.4f};{b-0.02:.4f};{b:.4f};1"
        p.append(f'<g opacity="0.45"><animate attributeName="opacity" values="0.45;0.45;1;1;0.45;0.45" keyTimes="{kt}" dur="{CYCLE}s" repeatCount="indefinite"/>'
                 f'<rect x="410" y="{cy-32}" width="64" height="64" rx="10" fill="{t["panel"]}" fill-opacity="0.85" stroke="{t[col]}" stroke-width="1.5"/>'
                 f'<g transform="translate(442,{cy}) scale(0.27)">{fn(t)}</g>'
                 f'<text x="442" y="{cy+46}" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="700" letter-spacing="1" fill="{t[col]}">{names[i]}</text></g>'
                 f'<rect x="406" y="{cy-36}" width="72" height="72" rx="12" fill="none" stroke="{t[col]}" stroke-width="2" filter="url(#blur)" opacity="0">{stage_anim(i, n)}</rect>')
    # floating glyphs in the free left/bottom margins
    glyphs = [("{ }", 50, 560, "yellow"), ("&gt;_", 95, 560, "green"), ("#!", 140, 560, "pink"),
              ("sudo", 195, 560, "green"), ("0x1F", 255, 560, "cyan"), ("λ", 305, 560, "purple"), ("py", 345, 560, "yellow")]
    for i, (g, x, y, c) in enumerate(glyphs):
        p.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="700" fill="{t[c]}" opacity="0.75">{g}'
                 f'<animate attributeName="opacity" values="0.3;0.9;0.3" dur="{2+i%3}s" repeatCount="indefinite"/></text>')
    # scan line
    p.append(f'<g clip-path="url(#mapclip)"><rect x="24" y="0" width="459" height="40" fill="url(#scan)">'
             f'<animate attributeName="y" values="20;576" dur="3.5s" repeatCount="indefinite"/></rect></g>')
    return "\n".join(p)


def system_info(t):
    p = [f'<text x="515" y="70" font-family="{FONT}" font-size="13" letter-spacing="2" fill="{t["cyan"]}" font-weight="700">SYSTEM.INFO</text>',
         f'<text x="640" y="70" font-family="{FONT}" font-size="11" fill="{t["green"]}">[ACCESS GRANTED]<animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/></text>',
         f'<rect x="1018" y="56" width="130" height="22" rx="11" fill="none" stroke="{t["cyan"]}" stroke-width="1"/>',
         f'<text x="1083" y="71" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{t["cyan"]}">@yogeshwaran2912</text>',
         f'<circle cx="1086" cy="40" r="4" fill="{t["red"]}"><animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/></circle>',
         f'<text x="1096" y="44" font-family="{FONT}" font-size="12" letter-spacing="1.5" fill="{t["red"]}" font-weight="700">LIVE</text>',
         f'<line x1="515" y1="82" x2="1148" y2="82" stroke="{t["border"]}" stroke-width="1"/>']
    cw = 7.8  # approx monospace glyph width at 13px
    y = 102
    for i, (label, value) in enumerate(ROWS):
        col = row_color(t, label)
        if "." in label:
            pre, rest = label.split(".", 1)
            lab = f'<tspan fill="{col}">{pre}.</tspan><tspan fill="{t["text"]}">{escape(rest)}</tspan>'
        else:
            lab = f'<tspan fill="{t["text"]}">{escape(label)}</tspan>'
        x1 = 515 + len(label) * cw + 8
        x2 = 1148 - len(value) * cw - 8
        begin = 0.15 + i * 0.08
        p.append(f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{begin:.2f}s" dur="0.4s" fill="freeze"/>'
                 f'<text x="515" y="{y}" font-family="{FONT}" font-size="13">{lab}</text>'
                 f'<line x1="{x1:.0f}" y1="{y-4}" x2="{x2:.0f}" y2="{y-4}" stroke="{t["dots"]}" stroke-dasharray="1.5 4"/>'
                 f'<text x="1148" y="{y}" text-anchor="end" font-family="{FONT}" font-size="13" fill="{col}">{escape(value)}</text></g>')
        y += 20
    # chips
    x, y = 515, 548
    palette = ["cyan", "green", "pink", "yellow", "purple", "red", "blue", "cyan"]
    for i, c in enumerate(CHIPS):
        w = len(c) * 7.2 + 18
        if x + w > 1148:
            x, y = 515, y + 26
        col = t[palette[i % len(palette)]]
        p.append(f'<rect x="{x}" y="{y-14}" width="{w:.0f}" height="20" rx="10" fill="{col}" fill-opacity="0.12" stroke="{col}"/>'
                 f'<text x="{x+w/2:.0f}" y="{y}" text-anchor="middle" font-family="{FONT}" font-size="11" font-weight="700" fill="{col}">{c}</text>')
        x += w + 8
    return "\n".join(p)


def terminal(t):
    top = 600
    colors = {"prompt": t["cyan"], "info": "#60A5FA", "ok": "#39FF88", "ai": "#C4B5FD", "warn": "#FBBF24"}
    p = [f'<rect x="24" y="{top}" width="1124" height="158" rx="6" fill="{t["term_bg"]}" stroke="{t["purple"]}" stroke-width="1"/>',
         f'<text x="24" y="{top-8}" font-family="{FONT}" font-size="11" letter-spacing="2" fill="{t["purple"]}">SECURITY.LOG <tspan fill="{t["muted"]}">// soc-ai@yogeshwaran:~</tspan></text>']
    dur = 14.0
    for i, (pre, txt, kind) in enumerate(TERMINAL):
        y = top + 24 + i * 19
        start = 0.5 + i * 1.3
        s, e = start / dur, (start + 0.9) / dur
        cid = f"tl{i}"
        width = (len(pre) + len(txt)) * 7.8 + 12
        p.append(f'<clipPath id="{cid}"><rect x="40" y="{y-14}" height="19" width="0">'
                 f'<animate attributeName="width" values="0;0;{width:.0f};{width:.0f};0" keyTimes="0;{s:.4f};{e:.4f};0.97;1" dur="{dur}s" repeatCount="indefinite"/></rect></clipPath>'
                 f'<text x="40" y="{y}" clip-path="url(#{cid})" font-family="{FONT}" font-size="13" xml:space="preserve">'
                 f'<tspan fill="{colors[kind]}" font-weight="700">{escape(pre)}</tspan><tspan fill="#E2E8F0">{escape(txt)}</tspan></text>')
    last_y = top + 24 + (len(TERMINAL) - 1) * 19
    p.append(f'<rect x="1120" y="{top+8}" width="8" height="14" fill="#39FF88"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>')
    return "\n".join(p)


def build(name):
    t = THEMES[name]
    rnd = random.Random(2912)
    parts = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
             gradients(t),
             f'<rect width="{W}" height="{H}" rx="10" fill="{t["bg"]}"/>',
             f'<rect width="{W}" height="34" rx="10" fill="{t["bar"]}"/><rect y="17" width="{W}" height="17" fill="{t["bar"]}"/>',
             f'<circle cx="20" cy="17" r="5.5" fill="#F87171"/><circle cx="38" cy="17" r="5.5" fill="#FBBF24"/><circle cx="56" cy="17" r="5.5" fill="#34D399"/>',
             f'<text x="590" y="21" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{t["muted"]}">'
             f'<tspan fill="{t["green"]}">root@yogeshwaran</tspan>:<tspan fill="{t["cyan"]}">~</tspan># ./profile.sh --secure --ai --live</text>',
             visual_map(t, rnd, name),
             system_info(t),
             terminal(t),
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="none" stroke="url(#neon)" stroke-opacity="0.7"/>',
             "</svg>"]
    (OUT / f"{name}.svg").write_text("\n".join(parts), encoding="utf-8")


for theme in THEMES:
    build(theme)
print("ok")
