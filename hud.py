"""Shared hologram-HUD styling for the profile SVGs (banner + stats cards).

Palette = Windows console colour codes  A (light green), 4 (red), 9 (light blue),
plus lighter / darker shades of those three only.
"""
import math

FONT = "'Fira Code','JetBrains Mono',Consolas,'Courier New',monospace"

A, C4, C9 = "#16C60C", "#C50F1F", "#3B78FF"   # color A / color 4 / color 9

T = dict(
    green=A, green_hi="#7DF56F", green_dim="#0E7A08", green_dk="#062B04",
    blue=C9, blue_hi="#9BB8FF", blue_dim="#1E3F8A",
    red=C4, red_hi="#FF4D5E",
    bg="#010401", bar="#031003", panel="#020A02", border="#0C3A09",
    text="#C9F7C4", muted="#5E9A57", dots="#145410",
    hood="#041804", face="#010401",
)
# aliases so older symbol drawings map onto the 3-colour palette
T.update(cyan=T["blue"], yellow=T["green_hi"], purple=T["blue_hi"], pink=T["red_hi"])

SERIES = ["green", "blue", "red_hi", "green_hi", "blue_hi", "red", "green_dim", "blue_dim"]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def mono(x, y, s, size=12, fill=None, extra="", anim=""):
    fill = fill or T["text"]
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" {extra}>{s}{anim}</text>'


def chamfer(x, y, w, h, c=12):
    return f"M{x+c},{y} L{x+w},{y} L{x+w},{y+h-c} L{x+w-c},{y+h} L{x},{y+h} L{x},{y+c} Z"


def stage_anim(i, n, dur, fade=0.02):
    a, b = i / n, (i + 1) / n
    kt = ";".join(f"{k:.4f}" for k in [0, a, min(a + fade, b), max(b - fade, a), b, 1])
    return (f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" '
            f'dur="{dur}s" repeatCount="indefinite"/>')


def arc_path(cx, cy, r, a0, a1):
    """Arc from angle a0 to a1 (degrees, 0 = up, clockwise)."""
    def pt(a):
        t = math.radians(a)
        return cx + r * math.sin(t), cy - r * math.cos(t)
    (x0, y0), (x1, y1) = pt(a0), pt(a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.1f},{y0:.1f} A{r},{r} 0 {large},1 {x1:.1f},{y1:.1f}"


def spin(cx, cy, dur, reverse=False):
    a, b = (360, 0) if reverse else (0, 360)
    return (f'<animateTransform attributeName="transform" type="rotate" from="{a} {cx} {cy}" '
            f'to="{b} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>')


def window(x, y, w, h, title, color=None, exit_btn=True, sub=""):
    """Console window in the style of the green multi-window hacker UI, with holo corner brackets."""
    color = color or T["green"]
    p = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{T["panel"]}" fill-opacity="0.93" stroke="{color}" stroke-width="1.4"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="22" fill="{color}" fill-opacity="0.14"/>',
         f'<line x1="{x}" y1="{y+22}" x2="{x+w}" y2="{y+22}" stroke="{color}" stroke-width="1"/>',
         # title-bar glyphs
         f'<rect x="{x+8}" y="{y+7}" width="8" height="8" fill="none" stroke="{color}"/>'
         f'<rect x="{x+10.5}" y="{y+9.5}" width="3" height="3" fill="{color}"/>',
         f'<g stroke="{color}" stroke-width="1.4"><line x1="{x+w-30}" y1="{y+15}" x2="{x+w-22}" y2="{y+15}"/>'
         f'<path d="M{x+w-15},{y+7} l8,8 M{x+w-7},{y+7} l-8,8"/></g>',
         mono(x + w / 2, y + 15, f'{title}<tspan fill="{T["muted"]}" font-weight="400">{sub}</tspan>', 12, color,
              'text-anchor="middle" font-weight="700" letter-spacing="1"')]
    # holographic corner brackets (blue) just outside the frame
    b, L = 5, 14
    for (cx, cy, dx, dy) in [(x - b, y - b, 1, 1), (x + w + b, y - b, -1, 1), (x - b, y + h + b, 1, -1), (x + w + b, y + h + b, -1, -1)]:
        p.append(f'<path d="M{cx},{cy+L*dy} L{cx},{cy} L{cx+L*dx},{cy}" fill="none" stroke="{T["blue"]}" stroke-width="1.6" opacity="0.9"/>')
    if exit_btn:
        bx, by = x + w - 62, y + h - 22
        p.append(f'<rect x="{bx}" y="{by}" width="54" height="16" fill="{T["panel"]}" stroke="{color}"/>'
                 f'<rect x="{bx+5}" y="{by+4}" width="8" height="8" fill="none" stroke="{color}"/>'
                 f'<path d="M{bx+5},{by+4} l8,8 M{bx+13},{by+4} l-8,8" stroke="{color}" stroke-width="0.8"/>'
                 + mono(bx + 34, by + 12, "EXIT", 10, color, 'text-anchor="middle" font-weight="700"'))
    return "\n".join(p)


def base_defs(extra=""):
    return f"""<defs>
<linearGradient id="neon" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{T['green']}"/><stop offset="0.55" stop-color="{T['blue']}"/><stop offset="1" stop-color="{T['red']}"/>
</linearGradient>
<linearGradient id="titleg" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{T['green']}"/><stop offset="0.6" stop-color="{T['green_hi']}"/><stop offset="1" stop-color="{T['blue_hi']}"/>
</linearGradient>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{T['green']}" stop-opacity="0"/><stop offset="1" stop-color="{T['green']}" stop-opacity="0.35"/>
</linearGradient>
<linearGradient id="bscan" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{T['blue']}" stop-opacity="0"/><stop offset="1" stop-color="{T['blue']}" stop-opacity="0.3"/>
</linearGradient>
<radialGradient id="holo"><stop offset="0" stop-color="{T['blue']}" stop-opacity="0.35"/><stop offset="1" stop-color="{T['blue']}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{T['green']}" stop-opacity="0.22"/><stop offset="1" stop-color="{T['green']}" stop-opacity="0"/></radialGradient>
<radialGradient id="vignette" cx="0.5" cy="0.45" r="0.75">
  <stop offset="0.6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.5"/>
</radialGradient>
<pattern id="scanlines" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" fill-opacity="0.35"/></pattern>
<pattern id="hex" width="24" height="41.6" patternUnits="userSpaceOnUse">
  <path d="M12,0 L24,6.93 L24,20.8 L12,27.7 L0,20.8 L0,6.93 Z M12,27.7 L12,41.6" fill="none" stroke="{T['green']}" stroke-opacity="0.06"/>
</pattern>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<filter id="neonglow" x="-20%" y="-50%" width="140%" height="200%">
  <feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="softglow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
{extra}
</defs>"""


def overlays(W, H, rnd, glitches=8):
    p = [f'<rect width="{W}" height="{H}" rx="8" fill="url(#scanlines)"/>',
         f'<rect width="{W}" height="{H}" rx="8" fill="url(#vignette)"/>',
         f'<rect x="0" y="0" width="{W}" height="120" fill="url(#bscan)" opacity="0.25">'
         f'<animate attributeName="y" values="-120;{H}" dur="9s" repeatCount="indefinite"/></rect>']
    for _ in range(glitches):
        gy, gx = rnd.uniform(40, H - 40), rnd.uniform(0, W * 0.75)
        gw, gh = rnd.uniform(W * 0.1, W * 0.45), rnd.uniform(2, 6)
        c = rnd.choice([T["blue"], T["red"], T["green"]])
        k = rnd.uniform(0.05, 0.9)
        p.append(f'<rect x="{gx:.0f}" y="{gy:.0f}" width="{gw:.0f}" height="{gh:.1f}" fill="{c}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0.5;0" keyTimes="0;{k:.3f};{k+0.01:.3f}" dur="{rnd.uniform(5, 9):.1f}s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    p.append(f'<rect width="{W}" height="{H}" rx="8" fill="#000" opacity="0">'
             f'<animate attributeName="opacity" values="0;0.12;0;0.06;0" keyTimes="0;0.6;0.61;0.63;0.64" dur="7s" calcMode="discrete" repeatCount="indefinite"/></rect>')
    return "\n".join(p)


def mini_reactor(cx, cy, r):
    """Small rotating hologram ring set (used on the stats cards)."""
    arcs = "".join(f'<path d="{arc_path(cx, cy, r+8, a, a+50)}" fill="none" stroke="{T["blue"]}" stroke-width="3"/>'
                   for a in (0, 120, 240))
    p = [f'<circle cx="{cx}" cy="{cy}" r="{r+14}" fill="url(#holo)"/>',
         f'<g>{arcs}{spin(cx, cy, 14, True)}</g>',
         f'<circle cx="{cx}" cy="{cy}" r="{r+3}" fill="none" stroke="{T["green"]}" stroke-opacity="0.6" stroke-dasharray="1.5 4">{spin(cx, cy, 30)}</circle>']
    return "\n".join(p)
