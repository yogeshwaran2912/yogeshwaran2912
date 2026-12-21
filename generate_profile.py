"""Generate dark.svg for the GitHub profile: "Y.O.G.I. HOLO-OS" hologram HUD theme.

Usage:  python generate_profile.py [repo-dir]
Pure SVG + SMIL animation (no JS, no web fonts) so it renders inside GitHub's <img>.
Palette: Windows console colours A (green), 4 (red), 9 (blue): see hud.py.
"""
import math
import random
import sys
from pathlib import Path

from hud import (FONT, T, arc_path, base_defs, chamfer, esc, mono, overlays,
                 spin, stage_anim, window)

W, H = 1180, 1296
CYCLE = 15.0

ROWS = [
    ("Subject", "Yogeshwaran TL"),
    ("Role", "Network Engineer & Cybersecurity Analyst"),
    ("Current", "Lab Administrator @ Vectra Technosoft"),
    ("Origin", "Chennai, Tamil Nadu, IN"),
    ("Edu.PG", "MCA Cybersecurity & Forensics (SRM)"),
    ("Edu.UG", "B.Sc. Networking (Cloud Computing)"),
    ("Status", "Bug Bounty + Red Team track"),
    ("Net.Core", "TCP/IP, VLAN, VPN, Routing & Switching"),
    ("Net.Cisco", "Cisco IOS, OSPF, ACL, NAT, SDN"),
    ("Sec.Arsenal", "Nmap, Wireshark, Burp Suite, Nessus, Metasploit"),
    ("Sec.Focus", "SOC, VAPT, DFIR, Recon, Red Teaming"),
    ("AI.Stack", "Python, PyTorch, Scikit-learn, Scapy"),
    ("Dev.Stack", "Python, Java, JavaScript, Flask, FastAPI"),
    ("Dev.Automation", "Selenium, Netmiko, Paramiko, openpyxl"),
    ("Infra", "AWS, Docker, Linux, Kali, Git"),
    ("Cert.CompTIA", "Security+, CySA+"),
    ("Cert.Network", "CCNA, Advantage Pro CNP"),
    ("Cert.Cloud", "AWS Solutions Architect L1 / L2"),
    ("Grid.Portfolio", "yogeshwaran-portfolio-eight.vercel.app"),
    ("Grid.LinkedIn", "in/yogeshwaran-tl"),
    ("Grid.GitHub", "yogeshwaran2912"),
]

CHIPS = ["NETWORKING", "SOC", "VAPT", "DFIR", "BUG BOUNTY", "RED TEAM", "SDN", "AI-SEC"]

ROLES = ["NETWORK ENGINEER", "CYBERSECURITY ANALYST", "BUG BOUNTY HUNTER", "PYTHON AUTOMATION DEV"]

# (name, percent): first three from the portfolio, the rest are editable estimates
SKILLS = [("NETWORKING", 95), ("CYBERSECURITY", 88), ("PY AUTOMATION", 85),
          ("RECON / BUG BOUNTY", 80), ("CLOUD / AWS", 75), ("PROGRAMMING", 65)]

PROJECTS = [("AI-NIDS", "Scapy · PyTorch · live IDS"), ("AegisPT", "FastAPI · compliance engine"),
            ("SDN Controller", "Ryu · OpenFlow · DDoS guard"), ("Net Monitor", "PySNMP · InfluxDB · Grafana"),
            ("Cisco Mini IOS", "cmd2 · OSPF · ACL · NAT"), ("Recon Framework", "Python · Selenium · threads")]

TERMINAL = [
    ("$ ", "sudo python3 ai_nids.py --iface eth0 --model pytorch", "prompt"),
    ("[*] ", "Live capture started :: 12,480 pkts/s classified", "info"),
    ("[!] ", "Port-scan pattern from 203.0.113.42  →  confidence 0.97", "warn"),
    ("[✓] ", "Source blocked · ACL pushed to Cisco edge via Netmiko", "ok"),
    ("$ ", "python3 aegispt.py --assess corp.lab --compliance iso27001", "prompt"),
    ("[+] ", "214 controls evaluated :: report.pdf generated", "info"),
    ("$ ", "ryu-manager sdn_ctrl.py --ddos-guard", "prompt"),
    ("[✓] ", "OpenFlow 1.3 online · DDoS mitigation ACTIVE", "ok"),
]

# dot-matrix world map: 45 rows x 120 cols (3° cells, lat 78°N..57°S), from Natural-Earth-derived outlines
WORLD = ['0000192fc7fff80000002003800000', '000018bec07ff800000201fff41000', '03c003cbf83fe0000c0037ffffff80',
         '87ffffffae3f80007fcff7ffffffff', '03ffffffbc1c0600effffffffffffe', '07fffff8300c0003dfffffffffff5c',
         '0083fff83a000022cfffffffffe040', '0000fffe3f0000209fffffffff80c0', '00007fffbf80005ffffffffffff080',
         '00001ffffc00001ffffffffffff000', '00001ffffc00001ffd7bffffffd000', '00001ffff800005df877ffffff9000',
         '00001fffe000007073fbfffff60000', '00001fffe000007097fbfffffa2000', '00000fffc000003e00fffffff0c000',
         '000007ff8000007f98fffffff90000', '000001f0800000fffef7fffff80000', '000000f0000001fffff8fffff00000',
         '00000060400001ffff7f1fdfc00000', '00000072080001ffff3e0f1e800000', '0000001e000003ffffbc0e1f080000',
         '00000003000003fffff00607000000', '000000011d0001fffff80601000000', '000000003f0000fffff80000040000',
         '000000003fe00043fff00008300000', '000000003fe00001ffe00006e00000', '000000007ff80001ffc00002688000',
         '000000007ffe0000ff800002007000', '000000007fff0000ff800000c03800', '000000003fff0000ff800000000000',
         '000000001ffe0000ffc80000019000', '000000000ffe0000ff98000007d800', '0000000007fe0000ff1000000ff800',
         '0000000007fc00007f3000003ffc00', '000000000ff000007e0000003ffe00', '000000000ff000007e0000003ffe00',
         '000000000fe000003c0000001ffe00', '000000000fc0000020000000103c00', '000000001f80000000000000001c02',
         '000000001e00000000000000000002', '000000000c00000000000000000004', '000000001c00000000000000000008',
         '000000001800000000000000000000', '000000001800000000000000000000', '000000000000000000000000000000']

ATTACKERS = [("NYC", -74.0, 40.7), ("LON", -0.1, 51.5), ("MOW", 37.6, 55.7),
             ("PEK", 116.4, 39.9), ("GRU", -46.6, -23.5), ("SYD", 151.2, -33.9)]
HOME = ("CHN", 80.27, 13.08)


# ---------- symbols (each drawn in a 200x200 box centred at 0,0) ----------
def sym_code(t):
    return f"""<text x="0" y="28" text-anchor="middle" font-family="{FONT}" font-size="96" font-weight="700" fill="url(#neon)">&lt;/&gt;</text>
<text x="0" y="78" text-anchor="middle" font-family="{FONT}" font-size="15" fill="{t['muted']}">{{ code: "secure" }}</text>"""


def sym_python(t):
    blue = ("M0,-92 C-36,-92 -40,-76 -40,-64 L-40,-46 L2,-46 L2,-38 L-60,-38 "
            "C-80,-38 -92,-22 -92,2 C-92,26 -80,40 -60,40 L-46,40 L-46,18 "
            "C-46,2 -32,-10 -16,-10 L24,-10 C38,-10 46,-20 46,-32 L46,-64 C46,-80 34,-92 0,-92 Z")
    return f"""<path d="{blue}" fill="{t['blue']}"/>
<circle cx="-22" cy="-70" r="7" fill="{t['bg']}"/>
<g transform="rotate(180)"><path d="{blue}" fill="{t['green']}"/><circle cx="-22" cy="-70" r="7" fill="{t['bg']}"/></g>"""


def sym_hacker(t):
    return f"""<path d="M0,-96 C-50,-96 -70,-40 -70,0 C-70,30 -80,60 -96,96 L96,96 C80,60 70,30 70,0 C70,-40 50,-96 0,-96 Z" fill="{t['hood']}" stroke="{t['green']}" stroke-width="3"/>
<path d="M0,-62 C-30,-62 -40,-30 -40,-4 C-40,30 -20,50 0,50 C20,50 40,30 40,-4 C40,-30 30,-62 0,-62 Z" fill="{t['face']}"/>
<path d="M-30,-8 L-8,-2 L-10,6 L-28,2 Z" fill="{t['red_hi']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></path>
<path d="M30,-8 L8,-2 L10,6 L28,2 Z" fill="{t['red_hi']}"><animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/></path>
<path d="M-14,26 Q0,34 14,26" fill="none" stroke="{t['green']}" stroke-width="2.5" stroke-linecap="round"/>
<rect x="-62" y="56" width="124" height="40" rx="4" fill="{t['face']}" stroke="{t['blue']}" stroke-width="2"/>
<text x="0" y="82" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{t['green']}">root@kali:~#</text>"""


def sym_shield(t):
    return f"""<path d="M0,-96 L76,-66 C76,6 50,62 0,94 C-50,62 -76,6 -76,-66 Z" fill="none" stroke="url(#neon)" stroke-width="5"/>
<path d="M0,-78 L60,-54 C60,4 40,48 0,76 C-40,48 -60,4 -60,-54 Z" fill="{t['blue']}" fill-opacity="0.1"/>
<rect x="-28" y="-6" width="56" height="44" rx="6" fill="{t['green']}"/>
<path d="M-18,-6 L-18,-22 C-18,-46 18,-46 18,-22 L18,-6" fill="none" stroke="{t['green']}" stroke-width="7"/>
<circle cx="0" cy="12" r="6" fill="{t['face']}"/><rect x="-2.5" y="14" width="5" height="14" fill="{t['face']}"/>"""


def sym_ai(t):
    layers = [[-60, -20, 20, 60], [-75, -25, 25, 75], [-40, 0, 40]]
    xs = [-70, 0, 70]
    lines, nodes = [], []
    cols = [t["green"], t["blue"], t["red_hi"]]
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
    return f"""<rect x="-86" y="-86" width="172" height="172" rx="14" fill="none" stroke="url(#neon)" stroke-width="3"/>
<g stroke="{t['blue']}" stroke-opacity="0.45" stroke-width="1.2">{''.join(lines)}</g>
{''.join(nodes)}"""


SYMBOLS = [
    (sym_code, "&lt;CODE/&gt; :: write.secure()", "blue", "CODE"),
    (sym_python, "&gt;&gt;&gt; import python", "green", "PYTHON"),
    (sym_hacker, "$ whoami → ethical_hacker", "red_hi", "HACKER"),
    (sym_shield, "[ CYBER.DEFENSE :: ARMED ]", "green", "CYBER"),
    (sym_ai, "ai.neural_net.detect(threats)", "blue", "A.I."),
]


# ---------------------------------------------------------------- header
def titlebar():
    return "\n".join([
        f'<rect width="{W}" height="30" rx="8" fill="{T["bar"]}"/><rect y="15" width="{W}" height="15" fill="{T["bar"]}"/>',
        f'<line x1="0" y1="30" x2="{W}" y2="30" stroke="{T["green"]}" stroke-opacity="0.6"/>',
        f'<rect x="10" y="8" width="14" height="14" fill="none" stroke="{T["green"]}"/><rect x="14" y="12" width="6" height="6" fill="{T["green"]}"/>',
        mono(34, 20, f'Y.O.G.I. <tspan fill="{T["muted"]}">HOLO-OS v7.2</tspan>', 12, T["green"], 'font-weight="700" letter-spacing="1"'),
        mono(W / 2, 20, f'<tspan fill="{T["green"]}">root@yogeshwaran</tspan>:<tspan fill="{T["blue"]}">~/ops</tspan># '
             f'./holo_interface --project --secure --live', 12, T["muted"], 'text-anchor="middle"'),
        f'<g stroke="{T["green"]}" stroke-width="1.4"><line x1="{W-62}" y1="19" x2="{W-52}" y2="19"/>'
        f'<rect x="{W-42}" y="10" width="10" height="9" fill="none"/>'
        f'<path d="M{W-22},10 l9,9 M{W-13},10 l-9,9" stroke="{T["red_hi"]}"/></g>',
    ])


def hero():
    p = []
    boot = "&gt; boot :: holo-projector online [OK] · biometric uplink [OK] · clearance: ROOT"
    p.append(f'<clipPath id="bootclip"><rect x="24" y="40" height="18" width="0">'
             f'<animate attributeName="width" values="0;560" dur="2.2s" fill="freeze"/></rect></clipPath>')
    p.append(mono(24, 54, boot, 10, T["muted"], 'clip-path="url(#bootclip)"'))

    name, x, y, fs = "YOGESHWARAN", 24, 120, 58
    attrs = f'font-family="{FONT}" font-size="{fs}" font-weight="800" letter-spacing="6"'
    kt = "0;0.40;0.41;0.43;0.45;0.80;0.81;0.83;0.85;1"

    def jitter(vals):
        return (f'<animateTransform attributeName="transform" type="translate" values="{vals}" keyTimes="{kt}" '
                f'dur="5s" calcMode="discrete" repeatCount="indefinite"/>')

    p.append(f'<text x="{x}" y="{y}" {attrs} fill="{T["red"]}" opacity="0.85" style="mix-blend-mode:screen">{name}'
             + jitter("-2,0;-2,0;-7,1;-2,0;-2,0;-2,0;4,-1;-2,0;-2,0;-2,0") + "</text>")
    p.append(f'<text x="{x}" y="{y}" {attrs} fill="{T["blue"]}" opacity="0.85" style="mix-blend-mode:screen">{name}'
             + jitter("2,0;2,0;6,-1;2,0;2,0;2,0;-5,1;2,0;2,0;2,0") + "</text>")
    p.append(f'<text x="{x}" y="{y}" {attrs} fill="url(#titleg)" filter="url(#neonglow)">{name}</text>')
    for cid, vals in (("slice1", "0,0;0,0;14,0;-9,0;0,0;0,0;0,0;0,0;0,0;0,0"),
                      ("slice2", "0,0;0,0;0,0;0,0;0,0;0,0;-16,0;11,0;0,0;0,0")):
        p.append(f'<g clip-path="url(#{cid})"><text x="{x}" y="{y}" {attrs} fill="{T["text"]}">{name}{jitter(vals)}</text></g>')
    p.append(f'<rect x="450" y="76" width="22" height="46" fill="{T["green"]}" filter="url(#softglow)">'
             f'<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    # holo underline
    p.append(f'<path d="M24,134 H420 l10,8 H470" fill="none" stroke="{T["blue"]}" stroke-width="1.5" opacity="0.8"/>')
    p.append(f'<circle r="3" fill="{T["blue_hi"]}" filter="url(#softglow)"><animateMotion path="M24,134 H420 l10,8 H470" dur="3s" repeatCount="indefinite"/></circle>')

    p.append(mono(24, 166, "role://", 13, T["muted"], 'font-weight="700"'))
    cols = ["green", "blue_hi", "red_hi", "green_hi"]
    for i, r in enumerate(ROLES):
        p.append(mono(84, 166, f'[ {esc(r)} ]', 13, T[cols[i]], 'font-weight="700" letter-spacing="1.5" opacity="0"',
                      stage_anim(i, len(ROLES), 12.0)))
    p.append(mono(24, 192, f'Lab Administrator <tspan fill="{T["blue"]}">@ Vectra Technosoft</tspan>  ·  MCA <tspan fill="{T["blue"]}">@ SRM</tspan>',
                  12, T["text"]))
    p.append(mono(24, 214, f'<tspan fill="{T["green"]}">▸</tspan> Building secure networks and the software that runs them.', 12, T["muted"]))
    p.append(mono(24, 236, f'<tspan fill="{T["green"]}">▸</tspan> 37 repos · 14+ projects · 7 certifications · Chennai, IN', 12, T["muted"]))

    # status block
    sx = 520
    p.append(f'<line x1="{sx-20}" y1="44" x2="{sx-20}" y2="244" stroke="{T["border"]}"/>')
    rows = [("THREAT.LVL", None), ("FIREWALL", ("ACTIVE · IDS/IPS", "green")),
            ("UPLINK", ("WIREGUARD // AES-256", "blue_hi")), ("NODE", ("CHN-IN-01", "green_hi")),
            ("SHIELD", ("100% · ZERO-TRUST", "green")), ("PING", None)]
    for i, (k, v) in enumerate(rows):
        yy = 70 + i * 30
        p.append(mono(sx, yy, k, 11, T["muted"], 'letter-spacing="1.5"'))
        if v:
            p.append(mono(sx + 98, yy, esc(v[0]), 12, T[v[1]], 'font-weight="700"'))
        elif k == "PING":
            for j, val in enumerate(["12ms", "9ms", "14ms", "11ms"]):
                p.append(mono(sx + 98, yy, val, 12, T["green"], 'font-weight="700" opacity="0"', stage_anim(j, 4, 4.0)))
            for j in range(16):
                hh = [3, 6, 9, 5, 12, 7, 4, 10, 8, 5, 11, 6, 9, 4, 7, 10][j]
                p.append(f'<rect x="{sx+150+j*5}" y="{yy-hh}" width="3" height="{hh}" fill="{T["blue"]}" opacity="0.8">'
                         f'<animate attributeName="opacity" values="0.3;1;0.3" dur="1.2s" begin="{j*0.07:.2f}s" repeatCount="indefinite"/></rect>')
        else:
            for s in range(12):
                c = T["green"] if s < 6 else (T["blue"] if s < 9 else T["red_hi"])
                k0 = s / 12 * 0.5
                p.append(f'<rect x="{sx+98+s*10}" y="{yy-10}" width="7" height="11" fill="{c}" opacity="0.15">'
                         f'<animate attributeName="opacity" values="0.15;0.15;1;1;0.15" keyTimes="0;{k0:.3f};{k0+0.02:.3f};0.85;1" dur="4s" repeatCount="indefinite"/></rect>')
            for lab, c, a, b in (("LOW", "green", 0, 0.25), ("ELEV", "blue_hi", 0.25, 0.375), ("CRIT", "red_hi", 0.375, 0.85)):
                vals, kts = ("1;0", f"0;{b}") if a == 0 else ("0;1;0", f"0;{a};{b}")
                p.append(mono(sx + 222, yy, lab, 11, T[c], 'font-weight="700" opacity="0"',
                              f'<animate attributeName="opacity" values="{vals}" keyTimes="{kts}" dur="4s" calcMode="discrete" repeatCount="indefinite"/>'))
    p.append(arc_reactor(930, 146, 96))
    p.append(counters(1068))
    return "\n".join(p)


def arc_reactor(cx, cy, R):
    """Iron-Man-style holographic HUD core: rotating tick rings, segmented coil, glowing core."""
    p = [f'<circle cx="{cx}" cy="{cy}" r="{R+26}" fill="url(#holo)"><animate attributeName="r" values="{R+18};{R+30};{R+18}" dur="3s" repeatCount="indefinite"/></circle>']
    # outer tick ring
    ticks = []
    for i in range(72):
        a = math.radians(i * 5)
        l = 9 if i % 6 == 0 else 4
        r0, r1 = R, R - l
        ticks.append(f'<line x1="{cx+r0*math.sin(a):.1f}" y1="{cy-r0*math.cos(a):.1f}" x2="{cx+r1*math.sin(a):.1f}" y2="{cy-r1*math.cos(a):.1f}"/>')
    p.append(f'<g stroke="{T["blue"]}" stroke-width="1.2" opacity="0.85">{"".join(ticks)}{spin(cx, cy, 60)}</g>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{R+6}" fill="none" stroke="{T["blue"]}" stroke-opacity="0.35"/>')
    # bracket arcs
    arcs = "".join(f'<path d="{arc_path(cx, cy, R-16, a, a+70)}" fill="none" stroke="{T["blue_hi"]}" stroke-width="4"/>' for a in (10, 130, 250))
    p.append(f'<g filter="url(#softglow)">{arcs}{spin(cx, cy, 16, True)}</g>')
    arcs2 = "".join(f'<path d="{arc_path(cx, cy, R-24, a, a+28)}" fill="none" stroke="{T["green"]}" stroke-width="2"/>' for a in range(0, 360, 45))
    p.append(f'<g>{arcs2}{spin(cx, cy, 24)}</g>')
    # segmented coil (24 segments lighting in sequence)
    for i in range(24):
        a0, a1 = i * 15 + 2, i * 15 + 13
        ro, ri = R - 32, R - 46
        def pt(a, r):
            t = math.radians(a)
            return f"{cx+r*math.sin(t):.1f},{cy-r*math.cos(t):.1f}"
        d = f"M{pt(a0, ro)} A{ro},{ro} 0 0,1 {pt(a1, ro)} L{pt(a1, ri)} A{ri},{ri} 0 0,0 {pt(a0, ri)} Z"
        p.append(f'<path d="{d}" fill="{T["blue"]}" opacity="0.25">'
                 f'<animate attributeName="opacity" values="0.25;1;0.25" dur="2.4s" begin="{i*0.1:.1f}s" repeatCount="indefinite"/></path>')
    # core
    rc = R - 52
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{rc}" fill="{T["bg"]}" stroke="{T["green"]}" stroke-width="2" filter="url(#softglow)"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{rc-6}" fill="none" stroke="{T["green"]}" stroke-opacity="0.4" stroke-dasharray="2 3">{spin(cx, cy, 8, True)}</circle>')
    p.append(mono(cx, cy + 2, "97.3%", 17, T["green_hi"], 'text-anchor="middle" font-weight="800" filter="url(#softglow)"'))
    p.append(mono(cx, cy + 16, "INTEGRITY", 7, T["muted"], 'text-anchor="middle" letter-spacing="1.5"'))
    # orbiting lock-on markers
    p.append(orbit_markers(cx, cy, R))
    # labels
    p.append(mono(cx - R - 24, cy + R - 4, "CORE.TEMP", 9, T["muted"], 'text-anchor="end" letter-spacing="1"'))
    p.append(mono(cx - R - 24, cy + R + 10, "NOMINAL", 11, T["green"], 'text-anchor="end" font-weight="700"'))
    p.append(f'<path d="M{cx-R-20},{cy+R+2} h14 l14,-14" fill="none" stroke="{T["blue"]}" stroke-opacity="0.7"/>')
    return "\n".join(p)


def orbit_markers(cx, cy, R):
    m = "".join(f'<path d="M{cx},{cy-R-12} l-5,-8 h10 z" fill="{T[c]}" transform="rotate({a} {cx} {cy})"/>'
                for a, c in ((0, "red_hi"), (120, "green"), (240, "blue_hi")))
    return f'<g>{m}{spin(cx, cy, 10)}</g>'


def counters(x):
    items = [("REPOS", "37", "green"), ("PROJECTS", "14+", "blue_hi"), ("CERTS", "07", "green_hi"), ("UPTIME", "99.9%", "red_hi")]
    p = []
    for i, (k, v, c) in enumerate(items):
        y = 44 + i * 50
        p.append(f'<path d="{chamfer(x, y, 88, 42, 7)}" fill="{T["panel"]}" stroke="{T[c]}" stroke-opacity="0.8"/>')
        p.append(mono(x + 8, y + 14, k, 9, T["muted"], 'letter-spacing="1.5"'))
        p.append(mono(x + 8, y + 35, v, 18, T[c], 'font-weight="800" filter="url(#softglow)"'))
        p.append(f'<rect x="{x+76}" y="{y+6}" width="5" height="5" fill="{T[c]}"><animate attributeName="opacity" values="1;0.2;1" dur="{1.2+i*0.3:.1f}s" repeatCount="indefinite"/></rect>')
    return "\n".join(p)


# ---------------------------------------------------------------- portrait window
def matrix_rain(rnd):
    chars = "01アイウエオカキクケコ{}<>#$%&λΣ01ABCDEF"
    out = [f'<g clip-path="url(#mapclip)" font-family="{FONT}" font-size="12" fill="{T["green"]}" opacity="0.22">']
    for x in range(32, 400, 17):
        n = rnd.randint(14, 26)
        spans = "".join(f'<tspan x="{x}" dy="14">{esc(rnd.choice(chars))}</tspan>' for _ in range(n))
        dur = rnd.uniform(5, 11)
        begin = -rnd.uniform(0, dur)
        out.append(f'<text y="0">{spans}<animateTransform attributeName="transform" type="translate" '
                   f'values="0,{-n*14};0,600" dur="{dur:.1f}s" begin="{begin:.1f}s" repeatCount="indefinite"/></text>')
    out.append("</g>")
    return "".join(out)


def load_man(root):
    """Original dot-matrix portrait animation, recoloured to the A/9 palette."""
    s = (root / "assets" / "man_dark.svg").read_text(encoding="utf-8")
    s = s[s.index("-->") + 3:s.rindex("</svg>")]
    return s.replace("#A78BFA", T["green"]).replace("#10B981", T["blue"])


def portrait(root, rnd):
    WY = 266  # window top
    n = len(SYMBOLS)
    p = [f'<rect x="24" y="58" width="459" height="518" fill="url(#hex)"/>',
         matrix_rain(rnd),
         f'<circle cx="235" cy="315" r="200" fill="url(#glow)"/>',
         load_man(root)]
    for i, (fn, label, col, _) in enumerate(SYMBOLS):
        p.append(mono(40, 78, f"// {label}", 10, T[col], 'font-weight="600" opacity="0"', stage_anim(i, n, CYCLE)))
    fx, fy = 250, 205
    p.append(f'<g fill="none" stroke="{T["blue"]}" opacity="0.9">'
             f'<circle cx="{fx}" cy="{fy}" r="74" stroke-width="1.5" stroke-dasharray="30 10 4 10">{spin(fx, fy, 12)}</circle>'
             f'<circle cx="{fx}" cy="{fy}" r="88" stroke="{T["green"]}" stroke-width="1" stroke-dasharray="2 5" stroke-opacity="0.7">{spin(fx, fy, 20, True)}</circle>'
             f'<path d="M{fx-100},{fy} h18 M{fx+82},{fy} h18 M{fx},{fy-100} v18 M{fx},{fy+82} v18" stroke-width="2"/>'
             f'<animate attributeName="opacity" values="0.9;0.4;0.9" dur="2.4s" repeatCount="indefinite"/></g>')
    p.append(f'<rect x="36" y="88" width="186" height="18" fill="{T["bg"]}" fill-opacity="0.85" stroke="{T["green"]}" stroke-width="0.8"/>'
             + mono(44, 101, "◉ TARGET LOCK :: 99.7% MATCH", 10, T["green"], 'font-weight="700"',
                    '<animate attributeName="opacity" values="1;0.3;1" dur="1.2s" repeatCount="indefinite"/>')
             + mono(36, 548, "BIO-HASH 0x7F3A·C21E·9B04·2912", 10, T["muted"], 'font-weight="700"'))
    for i, (fn, label, col, nm) in enumerate(SYMBOLS):
        cy = 116 + i * 92
        a, b = i / n, (i + 1) / n
        kt = f"0;{a:.4f};{a+0.02:.4f};{b-0.02:.4f};{b:.4f};1"
        p.append(f'<g opacity="0.4"><animate attributeName="opacity" values="0.4;0.4;1;1;0.4;0.4" keyTimes="{kt}" dur="{CYCLE}s" repeatCount="indefinite"/>'
                 f'<path d="{chamfer(410, cy-32, 64, 64, 10)}" fill="{T["panel"]}" fill-opacity="0.9" stroke="{T[col]}" stroke-width="1.5"/>'
                 f'<g transform="translate(442,{cy}) scale(0.27)">{fn(T)}</g>'
                 f'<text x="442" y="{cy+46}" text-anchor="middle" font-family="{FONT}" font-size="9" font-weight="700" letter-spacing="1" fill="{T[col]}">{nm}</text></g>'
                 f'<path d="{chamfer(406, cy-36, 72, 72, 12)}" fill="none" stroke="{T[col]}" stroke-width="2" filter="url(#blur)" opacity="0">{stage_anim(i, n, CYCLE)}</path>')
    p.append(f'<g clip-path="url(#mapclip)"><rect x="24" y="0" width="459" height="40" fill="url(#scan)">'
             f'<animate attributeName="y" values="20;576" dur="3.5s" repeatCount="indefinite"/></rect>'
             f'<rect x="24" y="0" width="459" height="1.5" fill="{T["green"]}" opacity="0.8">'
             f'<animate attributeName="y" values="60;616" dur="3.5s" repeatCount="indefinite"/></rect></g>')
    inner = f'<g transform="translate(0,{WY+22-58})">\n' + "\n".join(p) + "\n</g>"
    return window(24, WY, 459, 540, "Biometric Console", exit_btn=False, sub=" :: subject_scan") + "\n" + inner


# ---------------------------------------------------------------- dossier window
def row_color(label):
    pre = label.split(".")[0]
    return {"Sec": T["red_hi"], "AI": T["blue_hi"], "Net": T["blue"], "Dev": T["green"], "Infra": T["green"],
            "Cert": T["green_hi"], "Grid": T["blue_hi"], "Edu": T["blue"]}.get(pre, T["green"])


def dossier():
    x0, x1, top = 503, 1156, 266
    p = [window(x0, top, x1 - x0, 540, "Server #2912 - IP 10.29.12.1", sub=" | Access Granted")]
    lx, rx = x0 + 16, x1 - 16
    p.append(mono(lx, top + 44, f'SUBJECT.FILE <tspan fill="{T["green"]}">[DECRYPTED]</tspan>', 12, T["blue_hi"],
                  'font-weight="700" letter-spacing="1.5"'))
    p.append(f'<circle cx="{rx-150}" cy="{top+40}" r="4" fill="{T["red_hi"]}"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>')
    p.append(mono(rx - 140, top + 44, "LIVE", 11, T["red_hi"], 'font-weight="700" letter-spacing="1.5"'))
    p.append(f'<rect x="{rx-104}" y="{top+30}" width="104" height="20" fill="none" stroke="{T["blue"]}"/>')
    p.append(mono(rx - 52, top + 44, "@yogeshwaran2912", 9.5, T["blue_hi"], 'text-anchor="middle"'))
    p.append(f'<line x1="{lx}" y1="{top+56}" x2="{rx}" y2="{top+56}" stroke="{T["border"]}"/>')
    cw = 7.8
    y = top + 78
    p.append(f'<rect x="{lx-6}" y="{y-14}" width="{rx-lx+12}" height="18" fill="{T["blue"]}" opacity="0.09">'
             f'<animate attributeName="y" values="{y-14};{y-14+20*(len(ROWS)-1)}" dur="8s" repeatCount="indefinite"/></rect>')
    for i, (label, value) in enumerate(ROWS):
        col = row_color(label)
        if "." in label:
            pre, rest = label.split(".", 1)
            lab = f'<tspan fill="{col}">{pre}.</tspan><tspan fill="{T["text"]}">{esc(rest)}</tspan>'
        else:
            lab = f'<tspan fill="{T["text"]}">{esc(label)}</tspan>'
        xa = lx + len(label) * cw + 8
        xb = rx - len(value) * cw - 8
        begin = 0.8 + i * 0.11
        vw = len(value) * cw + 4
        p.append(f'<text x="{lx}" y="{y}" font-family="{FONT}" font-size="13">{lab}</text>'
                 f'<line x1="{xa:.0f}" y1="{y-4}" x2="{xb:.0f}" y2="{y-4}" stroke="{T["dots"]}" stroke-dasharray="1.5 4"/>'
                 f'<text x="{rx}" y="{y}" text-anchor="end" font-family="{FONT}" font-size="13" fill="{col}">{esc(value)}</text>'
                 f'<rect x="{rx-vw:.0f}" y="{y-12}" width="{vw:.0f}" height="15" fill="{col}">'
                 f'<animate attributeName="x" from="{rx-vw:.0f}" to="{rx+2}" begin="{begin:.2f}s" dur="0.45s" fill="freeze"/>'
                 f'<animate attributeName="width" from="{vw:.0f}" to="0" begin="{begin:.2f}s" dur="0.45s" fill="freeze"/></rect>')
        y += 20
    x, y = lx, top + 502
    palette = ["green", "blue", "red_hi", "green_hi", "blue_hi", "red_hi", "blue", "green"]
    for i, c in enumerate(CHIPS):
        w = len(c) * 6.6 + 16
        col = T[palette[i]]
        p.append(f'<path d="{chamfer(x, y-14, w, 20, 5)}" fill="{col}" fill-opacity="0.1" stroke="{col}"/>'
                 f'<text x="{x+w/2:.0f}" y="{y}" text-anchor="middle" font-family="{FONT}" font-size="10" font-weight="700" fill="{col}">{c}</text>')
        x += w + 6
    return "\n".join(p)


# ---------------------------------------------------------------- row 3
def threat_map(x, y, w, h):
    p = [window(x, y, w, h, "Threat Map", T["red_hi"], exit_btn=False, sub=" :: live intrusion attempts")]
    step = 4.3
    mx, my = x + 12, y + 28

    def proj(lon, lat):
        return mx + (lon + 180) / 3 * step, my + (78 - lat) / 3 * step

    dots = []
    for r, row in enumerate(WORLD):
        bits = bin(int(row, 16))[2:].zfill(120)
        for c, b in enumerate(bits):
            if b == "1":
                dots.append(f'<rect x="{mx+c*step:.1f}" y="{my+r*step:.1f}" width="2.8" height="2.8"/>')
    p.append(f'<g fill="{T["green"]}" opacity="0.55">{"".join(dots)}</g>')
    # lat/long grid
    p.append(f'<g stroke="{T["blue"]}" stroke-opacity="0.12">'
             + "".join(f'<line x1="{mx}" y1="{my+i*43:.0f}" x2="{mx+120*step:.0f}" y2="{my+i*43:.0f}"/>' for i in range(5))
             + "".join(f'<line x1="{mx+i*64.5:.0f}" y1="{my}" x2="{mx+i*64.5:.0f}" y2="{my+45*step:.0f}"/>' for i in range(9))
             + "</g>")
    hx, hy = proj(HOME[1], HOME[2])
    for i, (code, lon, lat) in enumerate(ATTACKERS):
        sx, sy = proj(lon, lat)
        mxp, myp = (sx + hx) / 2, (sy + hy) / 2
        dist = math.hypot(hx - sx, hy - sy)
        cx_, cy_ = mxp, myp - dist * 0.35
        d = f"M{sx:.1f},{sy:.1f} Q{cx_:.1f},{cy_:.1f} {hx:.1f},{hy:.1f}"
        L = dist * 1.25
        dur = 2.2 + i * 0.35
        p.append(f'<path d="{d}" fill="none" stroke="{T["red"]}" stroke-opacity="0.35" stroke-width="1"/>')
        p.append(f'<path d="{d}" fill="none" stroke="{T["red_hi"]}" stroke-width="2" stroke-linecap="round" stroke-dasharray="14 {L+40:.0f}" filter="url(#softglow)">'
                 f'<animate attributeName="stroke-dashoffset" values="14;{-L:.0f}" dur="{dur:.2f}s" begin="{i*0.5:.1f}s" repeatCount="indefinite"/></path>')
        p.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="3" fill="{T["red_hi"]}"><animate attributeName="opacity" values="1;0.2;1" dur="{0.8+i*0.15:.2f}s" repeatCount="indefinite"/></circle>')
        p.append(mono(sx + 5, sy - 4, code, 8, T["red_hi"], 'font-weight="700" opacity="0.9"'))
    # home shield
    for k in range(3):
        p.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="5" fill="none" stroke="{T["blue_hi"]}" stroke-width="1.5">'
                 f'<animate attributeName="r" values="4;26" dur="2.4s" begin="{k*0.8:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="1;0" dur="2.4s" begin="{k*0.8:.1f}s" repeatCount="indefinite"/></circle>')
    p.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="5" fill="{T["blue"]}" stroke="{T["blue_hi"]}" filter="url(#softglow)"/>')
    p.append(f'<rect x="{hx+10:.0f}" y="{hy+6:.0f}" width="116" height="16" fill="{T["bg"]}" fill-opacity="0.85" stroke="{T["blue"]}"/>'
             + mono(hx + 16, hy + 18, "CHN // SHIELD UP", 9.5, T["blue_hi"], 'font-weight="700"'))
    p.append(f'<rect x="{x+10}" y="{y+h-26}" width="250" height="18" fill="{T["bg"]}" fill-opacity="0.85" stroke="{T["red"]}"/>'
             + mono(x + 18, y + h - 13, f'BLOCKED <tspan fill="{T["green"]}">1,337</tspan> · ORIGINS <tspan fill="{T["red_hi"]}">6</tspan> · 24H', 10, T["text"], 'font-weight="700"'))
    return "\n".join(p)


def skills(x, y, w, h):
    p = [window(x, y, w, h, "Decoding Console", T["blue"], exit_btn=False, sub=" :: skills")]
    segs = 26
    for i, (name, pct) in enumerate(SKILLS):
        yy = y + 44 + i * 31
        c = ["green", "blue", "green_hi", "red_hi", "blue_hi", "green"][i]
        p.append(mono(x + 12, yy, name, 10.5, T["text"], 'font-weight="700"'))
        p.append(mono(x + w - 12, yy, f"{pct}%", 10.5, T[c], 'text-anchor="end" font-weight="700"'))
        on = round(pct / 100 * segs)
        sw = (w - 24) / segs
        for s in range(segs):
            sx = x + 12 + s * sw
            if s < on:
                b = 0.6 + i * 0.25 + s * 0.03
                p.append(f'<rect x="{sx:.1f}" y="{yy+5}" width="{sw-2:.1f}" height="8" fill="{T[c]}" opacity="0.12">'
                         f'<animate attributeName="opacity" to="1" begin="{b:.2f}s" dur="0.05s" fill="freeze"/></rect>')
            else:
                p.append(f'<rect x="{sx:.1f}" y="{yy+5}" width="{sw-2:.1f}" height="8" fill="{T[c]}" opacity="0.12"/>')
    return "\n".join(p)


def projects(x, y, w, h):
    p = [window(x, y, w, h, "Mission Log", T["green"], exit_btn=False, sub=" :: projects")]
    for i, (name, stack) in enumerate(PROJECTS):
        yy = y + 44 + i * 30
        c = T["red_hi"] if i == 0 else (T["blue"] if i % 2 else T["green"])
        p.append(f'<rect x="{x+12}" y="{yy-9}" width="6" height="6" fill="{c}"><animate attributeName="opacity" values="1;0.25;1" dur="{1+i*0.2:.1f}s" repeatCount="indefinite"/></rect>')
        p.append(mono(x + 26, yy - 1, esc(name), 12, T["green_hi"], 'font-weight="700"'))
        p.append(mono(x + w - 12, yy - 1, "[DEPLOYED]" if i % 3 else "[ARMED]", 9, c, 'text-anchor="end" font-weight="700"'))
        p.append(mono(x + 26, yy + 12, esc(stack), 9.5, T["muted"]))
    return "\n".join(p)


# ---------------------------------------------------------------- terminal + taskbar
def terminal(top):
    colors = {"prompt": T["blue_hi"], "info": T["blue"], "ok": T["green"], "warn": T["red_hi"]}
    p = [window(24, top, 1132, 178, "Coding Console", sub=" :: soc@yogi:~/incident")]
    dur = 16.0
    for i, (pre, txt, kind) in enumerate(TERMINAL):
        y = top + 42 + i * 17
        start = 0.4 + i * 1.3
        s, e = start / dur, (start + 0.9) / dur
        width = (len(pre) + len(txt) + 11) * 7.8 + 14
        anim = f'values="0;0;{width:.0f};{width:.0f};0" keyTimes="0;{s:.4f};{e:.4f};0.97;1" dur="{dur}s" repeatCount="indefinite"'
        ts = f"[00:00:{3*i+1:02d}] "
        p.append(f'<clipPath id="tl{i}"><rect x="38" y="{y-13}" height="17" width="0"><animate attributeName="width" {anim}/></rect></clipPath>'
                 f'<text x="40" y="{y}" clip-path="url(#tl{i})" font-family="{FONT}" font-size="12.5" xml:space="preserve">'
                 f'<tspan fill="{T["muted"]}">{ts}</tspan>'
                 f'<tspan fill="{colors[kind]}" font-weight="700">{esc(pre)}</tspan><tspan fill="{T["text"]}">{esc(txt)}</tspan></text>')
    p.append(f'<rect x="{1156-30}" y="{top+32}" width="9" height="15" fill="{T["green"]}"><animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    # side hex readout
    rnd = random.Random(29)
    for r in range(7):
        hexs = " ".join(f"{rnd.randint(0, 255):02X}" for _ in range(8))
        p.append(mono(1156 - 16, top + 56 + r * 14, hexs, 9.5, T["green_dim"], 'text-anchor="end"',
                      f'<animate attributeName="fill" values="{T["green_dim"]};{T["green"]};{T["green_dim"]}" dur="3s" begin="{r*0.3:.1f}s" repeatCount="indefinite"/>'))
    return "\n".join(p)


def taskbar(y):
    p = [f'<rect x="0" y="{y}" width="{W}" height="34" fill="{T["bar"]}"/>',
         f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{T["green"]}"/>',
         f'<rect x="8" y="{y+6}" width="70" height="22" fill="{T["green"]}" fill-opacity="0.18" stroke="{T["green"]}"/>',
         mono(43, y + 21, "▶ Start", 11, T["green_hi"], 'text-anchor="middle" font-weight="800"')]
    tabs = ["Biometric Console", "Server #2912", "Threat Map", "Decoding Console", "Coding Console"]
    x = 86
    for i, t in enumerate(tabs):
        w = len(t) * 6.6 + 28
        p.append(f'<rect x="{x}" y="{y+6}" width="{w:.0f}" height="22" fill="{T["panel"]}" stroke="{T["green"]}" stroke-opacity="0.7"/>'
                 f'<rect x="{x+6}" y="{y+13}" width="8" height="8" fill="none" stroke="{T["green"]}"/>'
                 + mono(x + 18, y + 21, t, 10, T["green"], 'font-weight="700"'))
        x += w + 5
    # power + system + clock
    px = 860
    p.append(f'<rect x="{px}" y="{y+10}" width="22" height="13" fill="none" stroke="{T["green"]}"/><rect x="{px+22}" y="{y+14}" width="3" height="5" fill="{T["green"]}"/>')
    for k in range(4):
        p.append(f'<rect x="{px+3+k*5}" y="{y+13}" width="3.5" height="7" fill="{T["green"]}">'
                 f'<animate attributeName="opacity" values="1;1;0.15;1" keyTimes="0;{0.2*k+0.1:.1f};{0.2*k+0.15:.2f};1" dur="5s" repeatCount="indefinite"/></rect>')
    p.append(mono(px + 32, y + 22, "Power", 13, T["green"], 'font-weight="700"'))
    p.append(mono(px + 92, y + 22, "≡ System", 13, T["green"], 'font-weight="700"'))
    # ticking clock (seconds digits cycle)
    cx = 1060
    p.append(f'<rect x="{cx-6}" y="{y+6}" width="114" height="22" fill="{T["panel"]}" stroke="{T["green"]}"/>')
    p.append(mono(cx, y + 22, "◷ 04:20:", 13, T["green_hi"], 'font-weight="700"'))
    for s in range(60):
        p.append(mono(cx + 70, y + 22, f"{s:02d}", 13, T["green_hi"], 'font-weight="700" opacity="0"',
                      f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;{s/60:.4f};{(s+1)/60:.4f}" dur="60s" calcMode="discrete" repeatCount="indefinite"/>'))
    p.append(mono(cx + 92, y + 22, "IST", 9, T["muted"]))
    return "\n".join(p)


def build(root):
    rnd = random.Random(2912)
    extra = (f'<clipPath id="mapclip"><rect x="24" y="58" width="459" height="518"/></clipPath>'
             f'<clipPath id="slice1"><rect x="0" y="94" width="{W}" height="9"/></clipPath>'
             f'<clipPath id="slice2"><rect x="0" y="110" width="{W}" height="6"/></clipPath>')
    row3, rh = 824, 226
    parts = [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
             base_defs(extra),
             f'<rect width="{W}" height="{H}" rx="8" fill="{T["bg"]}"/>',
             f'<rect width="{W}" height="{H}" rx="8" fill="url(#hex)"/>',
             titlebar(),
             hero(),
             portrait(root, rnd),
             dossier(),
             threat_map(24, row3, 540, rh),
             skills(580, row3, 280, rh),
             projects(876, row3, 280, rh),
             terminal(1066),
             taskbar(H - 34),
             overlays(W, H, rnd),
             f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="8" fill="none" stroke="url(#neon)" stroke-opacity="0.8"/>',
             "</svg>"]
    (root / "dark.svg").write_text("\n".join(parts), encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent)
    print("ok")
