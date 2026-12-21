"""Build hologram-styled GitHub stats + top-languages cards (stats.svg, langs.svg).

Runs in GitHub Actions (uses GITHUB_TOKEN + GraphQL). Without a token it falls back to the
public REST API + the public contributions page, so you can preview it locally:
    python generate_stats.py dist [username]
"""
import datetime as dt
import json
import os
import random
import re
import sys
import urllib.request
from pathlib import Path

from hud import SERIES, T, arc_path, base_defs, esc, mini_reactor, mono, overlays, spin, window

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dist")
USER = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("GH_USER", "yogeshwaran2912")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
W, H = 580, 300


def http(url, data=None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": "profile-hud-generator",
                                                          "Accept": "application/vnd.github+json"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


QUERY = """query($login:String!){ user(login:$login){
  followers{totalCount}
  contributionsCollection{
    totalCommitContributions totalPullRequestContributions totalIssueContributions restrictedContributionsCount
    contributionCalendar{ totalContributions weeks{ contributionDays{ contributionCount date } } } }
  repositories(first:100, ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC){
    totalCount
    nodes{ stargazerCount forkCount languages(first:10, orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name } } } } } } }"""


def levels_from_counts(counts):
    nz = sorted(c for c in counts if c > 0)
    if not nz:
        return [0] * len(counts)
    q = [nz[int(len(nz) * f)] for f in (0.25, 0.5, 0.75)]
    return [0 if c == 0 else 1 + sum(c > t for t in q) for c in counts]


def fetch():
    if TOKEN:
        body = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
        u = json.loads(http("https://api.github.com/graphql", body))["data"]["user"]
        cc = u["contributionsCollection"]
        days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
        langs = {}
        for r in u["repositories"]["nodes"]:
            for e in r["languages"]["edges"]:
                langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
        return dict(
            total=cc["contributionCalendar"]["totalContributions"] + cc["restrictedContributionsCount"],
            commits=cc["totalCommitContributions"], prs=cc["totalPullRequestContributions"],
            issues=cc["totalIssueContributions"], repos=u["repositories"]["totalCount"],
            stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
            forks=sum(r["forkCount"] for r in u["repositories"]["nodes"]),
            followers=u["followers"]["totalCount"],
            levels=levels_from_counts([d["contributionCount"] for d in days]), langs=langs)
    # ---- no token: public REST + contributions page (preview only) ----
    user = json.loads(http(f"https://api.github.com/users/{USER}"))
    repos = [r for r in json.loads(http(f"https://api.github.com/users/{USER}/repos?per_page=100")) if not r["fork"]]
    langs = {}
    for r in repos:
        if r.get("language"):
            langs[r["language"]] = langs.get(r["language"], 0) + max(r.get("size", 1), 1)
    html = http(f"https://github.com/users/{USER}/contributions")
    m = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
    cells = sorted(re.findall(r'data-date="([\d-]+)"[^>]*?data-level="(\d)"', html))
    return dict(total=int(m.group(1).replace(",", "")) if m else 0, commits=None, prs=None, issues=None,
                repos=len(repos), stars=sum(r["stargazers_count"] for r in repos),
                forks=sum(r["forks_count"] for r in repos), followers=user["followers"],
                levels=[int(l) for _, l in cells], langs=langs)


def fmt(v):
    return "—" if v is None else f"{v:,}"


def svg_open(extra_defs=""):
    return [f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
            base_defs(extra_defs), f'<rect width="{W}" height="{H}" rx="8" fill="{T["bg"]}"/>',
            f'<rect width="{W}" height="{H}" rx="8" fill="url(#hex)"/>']


def svg_close(rnd):
    return [overlays(W, H, rnd, glitches=3),
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="8" fill="none" stroke="url(#neon)" stroke-opacity="0.8"/>', "</svg>"]


def stats_card(d):
    rnd = random.Random(1)
    p = svg_open()
    p.append(window(10, 10, W - 20, H - 20, "Telemetry", sub=f" :: github.com/{USER}", exit_btn=False))
    # left: contribution reactor gauge
    cx, cy, r = 112, 140, 62
    frac = min(1.0, d["total"] / 1000) if d["total"] else 0.02
    p.append(mini_reactor(cx, cy, r))
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r-6}" fill="none" stroke="{T["green_dk"]}" stroke-width="8"/>')
    p.append(f'<path d="{arc_path(cx, cy, r-6, 0, max(1, frac*359.9))}" fill="none" stroke="{T["green"]}" stroke-width="8" stroke-linecap="butt" filter="url(#softglow)"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r-16}" fill="none" stroke="{T["blue"]}" stroke-opacity="0.5" stroke-dasharray="2 4">{spin(cx, cy, 12, True)}</circle>')
    p.append(mono(cx, cy + 4, fmt(d["total"]), 22, T["green_hi"], 'text-anchor="middle" font-weight="800" filter="url(#softglow)"'))
    p.append(mono(cx, cy + 20, "CONTRIBS / 1Y", 8, T["muted"], 'text-anchor="middle" letter-spacing="1.2"'))
    p.append(mono(cx, cy + r + 30, f'SYNC <tspan fill="{T["green"]}">OK</tspan> · {dt.datetime.utcnow():%Y-%m-%d} UTC', 9, T["muted"], 'text-anchor="middle"'))
    # right: telemetry rows
    rows = [("Contributions.1Y", d["total"], "green"), ("Commits.1Y", d["commits"], "green_hi"),
            ("PullRequests.1Y", d["prs"], "blue_hi"), ("Issues.1Y", d["issues"], "blue"),
            ("PublicRepos", d["repos"], "green"), ("StarsEarned", d["stars"], "red_hi"), ("Followers", d["followers"], "blue_hi")]
    lx, rx, y = 210, W - 28, 58
    for i, (k, v, c) in enumerate(rows):
        val = fmt(v)
        p.append(mono(lx, y, esc(k), 12, T["text"]))
        p.append(f'<line x1="{lx+len(k)*7.3+6:.0f}" y1="{y-4}" x2="{rx-len(val)*7.3-6:.0f}" y2="{y-4}" stroke="{T["dots"]}" stroke-dasharray="1.5 4"/>')
        p.append(mono(rx, y, val, 12, T[c], 'text-anchor="end" font-weight="700"'))
        y += 20
    # bottom: heat-map of the last 26 weeks
    lv = d["levels"][-26 * 7:]
    shades = [T["green_dk"], T["green_dim"], "#12A00A", T["green"], T["green_hi"]]
    hx, hy, cs = lx, 214, 9.6
    p.append(mono(lx, hy - 6, "ACTIVITY.26W", 9, T["muted"], 'letter-spacing="1.5"'))
    for i, l in enumerate(lv):
        col, row = divmod(i, 7)
        p.append(f'<rect x="{hx+col*cs:.1f}" y="{hy+row*cs:.1f}" width="{cs-2:.1f}" height="{cs-2:.1f}" fill="{shades[min(l, 4)]}"'
'/>')
    p += svg_close(rnd)
    return "\n".join(p)


def langs_card(d):
    rnd = random.Random(2)
    p = svg_open()
    p.append(window(10, 10, W - 20, H - 20, "Language Core", T["blue"], sub=" :: byte analysis", exit_btn=False))
    items = sorted(d["langs"].items(), key=lambda kv: -kv[1])[:8]
    total = sum(v for _, v in items) or 1
    cx, cy, r = 112, 150, 64
    p.append(mini_reactor(cx, cy, r))
    a = 0.0
    segs = []
    for i, (name, v) in enumerate(items):
        span = v / total * 360
        if span > 1.5:
            segs.append(f'<path d="{arc_path(cx, cy, r-8, a + 0.8, a + span - 0.8)}" fill="none" stroke="{T[SERIES[i]]}" stroke-width="14"/>')
        a += span
    p.append(f'<g filter="url(#softglow)">{"".join(segs)}{spin(cx, cy, 40)}</g>')
    top = items[0] if items else ("—", 0)
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r-20}" fill="{T["bg"]}" stroke="{T["blue"]}" stroke-opacity="0.5"/>')
    p.append(mono(cx, cy - 4, esc(top[0][:10]), 12, T["green_hi"], 'text-anchor="middle" font-weight="800"'))
    p.append(mono(cx, cy + 14, f"{top[1]/total*100:.1f}%", 14, T["blue_hi"], 'text-anchor="middle" font-weight="800"'))
    p.append(mono(cx, cy + r + 28, f"{len(d['langs'])} LANGUAGES DETECTED", 9, T["muted"], 'text-anchor="middle" letter-spacing="1"'))
    lx, rx, y = 210, W - 28, 52
    for i, (name, v) in enumerate(items):
        pct = v / total * 100
        c = T[SERIES[i]]
        p.append(f'<rect x="{lx}" y="{y-8}" width="7" height="7" fill="{c}"/>')
        p.append(mono(lx + 13, y, esc(name), 11.5, T["text"], 'font-weight="700"'))
        p.append(mono(rx, y, f"{pct:.1f}%", 11.5, c, 'text-anchor="end" font-weight="700"'))
        bw = (rx - lx) * pct / 100
        p.append(f'<rect x="{lx}" y="{y+5}" width="{rx-lx}" height="4" fill="{c}" opacity="0.12"/>'
                 f'<rect x="{lx}" y="{y+5}" width="0" height="4" fill="{c}">'
                 f'<animate attributeName="width" to="{max(bw, 2):.1f}" begin="{0.4+i*0.15:.2f}s" dur="0.6s" fill="freeze"/></rect>')
        y += 28
    p += svg_close(rnd)
    return "\n".join(p)


if __name__ == "__main__":
    data = fetch()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "stats.svg").write_text(stats_card(data), encoding="utf-8")
    (OUT / "langs.svg").write_text(langs_card(data), encoding="utf-8")
    print("ok", {k: v for k, v in data.items() if k not in ("levels", "langs")}, len(data["langs"]), "langs")
