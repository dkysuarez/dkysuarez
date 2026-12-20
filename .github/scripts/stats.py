"""Generates assets/stats.svg from the GitHub GraphQL API (run by GitHub Actions).

Usage: GITHUB_TOKEN=... USERNAME=... python stats.py [mock.json]
"""
import json, os, sys, urllib.request
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "assets", "stats.svg")
SKIP_LANGS = {"HTML", "CSS", "SCSS", "Less", "PowerShell", "Batchfile", "Dockerfile", "Makefile", "Procfile"}

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      restrictedContributionsCount
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes { stargazerCount languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } } }
    }
  }
}"""


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fmt(n):
    return f"{n/1000:.1f}k" if n >= 10000 else f"{n:,}"


def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today may still be empty
        i -= 1
    while i >= 0 and counts[i]:
        current += 1; i -= 1
    return current, longest


def build(u):
    cc = u["contributionsCollection"]
    cal = cc["contributionCalendar"]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    total = cal["totalContributions"]
    current, longest = streaks(days)
    repos = u["repositories"]
    stars = sum(n["stargazerCount"] for n in repos["nodes"])

    langs = {}
    for n in repos["nodes"]:
        for e in n["languages"]["edges"]:
            name = e["node"]["name"]
            if name in SKIP_LANGS:
                continue
            langs.setdefault(name, [0, e["node"]["color"] or "#8B949E"])
            langs[name][0] += e["size"]
    top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
    lsum = sum(v[0] for _, v in top) or 1

    W, H = 1200, 470
    css = open(os.path.join(HERE, "fonts.css")).read()
    o = []
    o.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub stats for {esc(u.get('login','dkysuarez'))}"><style>{css}
.l{{font-family:JB;font-size:12px;fill:#6E7681;letter-spacing:2px;font-weight:700}}
.v{{font-family:SG;font-weight:700;fill:#F0F6FC}}
.s{{font-family:JB;font-size:13px;fill:#8B949E}}
.fade{{opacity:0;animation:in .8s ease forwards}}
@keyframes in{{to{{opacity:1}}}}
</style>
<defs>
  <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#FFFFFF" stroke-opacity="0.03"/></pattern>
  <radialGradient id="g1" cx="0.15" cy="0" r="0.7"><stop offset="0" stop-color="#1F6FEB" stop-opacity="0.22"/><stop offset="1" stop-color="#1F6FEB" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx="0.95" cy="1" r="0.6"><stop offset="0" stop-color="#A855F7" stop-opacity="0.22"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></radialGradient>
  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A855F7" stop-opacity="0.45"/><stop offset="1" stop-color="#A855F7" stop-opacity="0"/></linearGradient>
  <linearGradient id="line" x1="0" x2="1"><stop offset="0" stop-color="#00D9FF"/><stop offset="1" stop-color="#A855F7"/></linearGradient>
  <clipPath id="bar"><rect x="640" y="96" width="520" height="12" rx="6"/></clipPath>
</defs>
<rect width="{W}" height="{H}" rx="18" fill="#0B0F17"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#grid)"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#g1)"/>
<rect width="{W}" height="{H}" rx="18" fill="url(#g2)"/>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="17.5" fill="none" stroke="#30363D"/>''')

    # KPI grid (left)
    kpis = [
        ("CONTRIBUTIONS", fmt(total), "last 12 months"),
        ("COMMITS", fmt(cc["totalCommitContributions"]), "last 12 months"),
        ("BEST STREAK", f"{longest}d", f"current: {current} days"),
        ("PULL REQUESTS", fmt(cc["totalPullRequestContributions"]), "last 12 months"),
        ("PUBLIC REPOS", fmt(repos["totalCount"]), f"{stars} star{'' if stars == 1 else 's'} earned"),
        ("FOLLOWERS", fmt(u["followers"]["totalCount"]), "on GitHub"),
    ]
    o.append('<text x="40" y="58" class="l">BY THE NUMBERS</text><path d="M40 72 H580" stroke="#30363D"/>')
    for i, (lab, val, sub) in enumerate(kpis):
        col, row = i % 3, i // 3
        x, y = 40 + col * 185, 92 + row * 118
        accent = ["#00D9FF", "#58A6FF", "#A855F7"][col]
        o.append(f'''<g class="fade" style="animation-delay:{i*0.12:.2f}s">
  <rect x="{x}" y="{y}" width="170" height="104" rx="12" fill="#0D1117" stroke="#30363D"/>
  <rect x="{x}" y="{y}" width="3" height="104" rx="1.5" fill="{accent}"/>
  <text x="{x+18}" y="{y+26}" class="l" style="font-size:10px">{lab}</text>
  <text x="{x+18}" y="{y+66}" class="v" font-size="34">{esc(val)}</text>
  <text x="{x+18}" y="{y+88}" class="s" style="font-size:11px">{esc(sub)}</text>
</g>''')

    # Languages (right)
    o.append('<text x="640" y="58" class="l">TOP LANGUAGES</text><path d="M640 72 H1160" stroke="#30363D"/>')
    o.append('<g clip-path="url(#bar)"><rect x="640" y="96" width="520" height="12" fill="#161B22"/>')
    x = 640.0
    for name, (size, color) in top:
        w = 520 * size / lsum
        o.append(f'<rect x="{x:.1f}" y="96" width="{w:.1f}" height="12" fill="{color}"><animate attributeName="width" from="0" to="{w:.1f}" dur="1s" fill="freeze"/></rect>')
        x += w
    o.append('</g>')
    for i, (name, (size, color)) in enumerate(top):
        col, row = i % 2, i // 2
        lx, ly = 640 + col * 270, 140 + row * 32
        pct = 100 * size / lsum
        o.append(f'<circle cx="{lx+6}" cy="{ly-4}" r="5" fill="{color}"/><text x="{lx+20}" y="{ly}" font-family="SG" font-weight="500" font-size="15" fill="#E6EDF3">{esc(name)}</text><text x="{lx+250}" y="{ly}" text-anchor="end" class="s">{pct:.1f}%</text>')

    # Highlights (right, under languages)
    active = sum(1 for d in days if d["contributionCount"])
    best = max(days, key=lambda d: d["contributionCount"]) if days else {"date": "-", "contributionCount": 0}
    hl = [("ACTIVE DAYS", str(active), "with contributions"),
          ("BEST DAY", str(best["contributionCount"]), best["date"]),
          ("PRIVATE", fmt(cc["restrictedContributionsCount"]), "in private repos")]
    o.append('<text x="640" y="262" class="l">HIGHLIGHTS</text><path d="M640 276 H1160" stroke="#30363D"/>')
    for i, (lab, val, sub) in enumerate(hl):
        hx = 640 + i * 180
        o.append(f'<g class="fade" style="animation-delay:{0.7+i*0.12:.2f}s"><text x="{hx}" y="298" class="l" style="font-size:10px">{lab}</text><text x="{hx}" y="326" class="v" font-size="24">{esc(val)}</text><text x="{hx}" y="343" class="s" style="font-size:11px">{esc(sub)}</text></g>')

    # Contribution activity (bottom): weekly totals as an area chart
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    o.append('<text x="40" y="374" class="l">WEEKLY ACTIVITY</text>')
    o.append(f'<text x="1160" y="374" text-anchor="end" class="s">{esc(days[0]["date"] if days else "")}  to  {esc(days[-1]["date"] if days else "")}</text>')
    cx0, cx1, cy0, cy1 = 40, 1160, 388, 446
    mx = max(weeks) or 1
    n = max(len(weeks) - 1, 1)
    pts = [(cx0 + (cx1 - cx0) * i / n, cy1 - (cy1 - cy0) * (v / mx) ** 0.6) for i, v in enumerate(weeks)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    o.append(f'<path d="M{cx0},{cy1} L{line} L{cx1},{cy1} Z" fill="url(#area)"/>')
    o.append(f'<polyline points="{line}" fill="none" stroke="url(#line)" stroke-width="2" stroke-linejoin="round" stroke-dasharray="3000" stroke-dashoffset="3000"><animate attributeName="stroke-dashoffset" from="3000" to="0" dur="2s" fill="freeze"/></polyline>')
    bx, by = max(pts, key=lambda p: -p[1])
    o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="4" fill="#00D9FF"><animate attributeName="r" values="3;6;3" dur="2s" repeatCount="indefinite"/></circle>')
    o.append(f'<text x="1160" y="{H-6}" text-anchor="end" font-family="JB" font-size="10" fill="#484F58">updated {date.today().isoformat()}</text>')
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        user = json.load(open(sys.argv[1]))
    else:
        login = os.environ["USERNAME"]
        user = fetch(login, os.environ["GITHUB_TOKEN"]); user["login"] = login
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(build(user))
    print("wrote", OUT)
