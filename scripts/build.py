"""Redraw the README images from live GitHub data.

hero-*.svg   one ridge per day for the last 61 days; x = hour of day (IST); peaks = commits, issues and PRs
impact-*.svg open-source issues and PRs filed in other people's repos, per repo
Standard library only. Set GITHUB_TOKEN for higher rate limits.
"""
import json, math, os, urllib.request, urllib.parse
from collections import OrderedDict
from datetime import datetime, timedelta, timezone

USER = "ishan-nerlekar"
IST = timezone(timedelta(hours=5, minutes=30))
DAYS = 61
OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
THEMES = {  # page background, text, muted, rule: GitHub's own dark and light palettes
    "dark": ("#0d1117", "#e6edf3", "#7d8590", "#30363d"),
    "light": ("#ffffff", "#1f2328", "#59636e", "#d1d9e0"),
}
# Numbers from the grader audit that the API can't derive
AUDITED = "15"
TB2 = "12 / 26"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'DejaVu Sans Mono',monospace"
SANS = "'Inter',-apple-system,'Segoe UI','Helvetica Neue',Arial,sans-serif"


def search(kind, q):
    items, page = [], 1
    while True:
        url = f"https://api.github.com/search/{kind}?" + urllib.parse.urlencode({"q": q, "per_page": 100, "page": page})
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": USER})
        if os.environ.get("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        items += data["items"]
        if len(items) >= data["total_count"] or not data["items"] or page == 10:
            return items
        page += 1


def ist(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(IST)


def activity(start):
    since = start.isoformat()
    times = [ist(c["commit"]["author"]["date"]) for c in search("commits", f"author:{USER} author-date:>={since}")]
    for t in ("issue", "pr"):
        times += [ist(i["created_at"]) for i in search("issues", f"author:{USER} is:{t} created:>={since}")]
    byday = {}
    for t in times:
        d = (t.date() - start).days
        if 0 <= d < DAYS:
            byday.setdefault(d, []).append(t.hour + t.minute / 60)
    return byday


def upstream():
    rows = OrderedDict()
    for t in ("issue", "pr"):
        for i in search("issues", f"author:{USER} is:{t} -user:{USER}"):
            rows.setdefault(i["repository_url"].split("/repos/")[1], []).append(i["state"])
    return sorted(rows.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))


def hero(byday, start, theme):
    BG, FG, MU, _ = THEMES[theme]
    W, H, P, x0, x1, top, gap, AMP = 840, 466, 64, 150, 690, 104, 4.4, 78

    def raw(hours):
        return [sum(math.exp(-((k / (P - 1) * 24 - h) / 0.55) ** 2) for h in hours) for k in range(P)]

    peak = max([max(raw(h)) for h in byday.values()] + [1])

    def row(i, ph):
        v, base, pts = raw(byday.get(i, [])), top + i * gap, []
        for k in range(P):
            u = k / (P - 1)
            shimmer = 0.45 * math.sin(u * 31 + ph + i * 1.3) + 0.3 * math.sin(u * 57 - ph * 2 + i)
            h = math.sqrt(v[k] / peak) * AMP * (1 + 0.08 * math.sin(ph + i)) + shimmer + 1
            pts.append(f"{x0 + u * (x1 - x0):.1f} {base - h:.1f}")
        return "M" + " L".join(pts) + f" L{x1} {base + 12} L{x0} {base + 12}Z"

    rows = "".join(
        f'<path><animate attributeName="d" dur="3.2s" repeatCount="indefinite" values="'
        + ";".join(row(i, f * math.pi / 2) for f in range(4)) + ";" + row(i, 0) + '"/></path>'
        for i in range(DAYS))
    last = top + (DAYS - 1) * gap
    total = sum(map(len, byday.values()))
    day = lambda i: (start + timedelta(days=i)).strftime("%d %b").upper()
    labels = "".join(f'<text x="{x0 - 14}" y="{top + i * gap + 2:.0f}" text-anchor="end" class="m">{day(i)}</text>' for i in (0, DAYS // 2, DAYS - 1))
    ticks = "".join(f'<text x="{x0 + (x1 - x0) * h / 24:.0f}" y="{last + 24}" text-anchor="middle" class="m">{h:02d}</text>' for h in range(0, 25, 6))
    glow = ' filter="url(#gl)"' if theme == "dark" else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ishan Nerlekar. Ridgeline chart of {total} commits, issues and pull requests over the last {DAYS} days, by hour of day.">
<style>
text{{font-family:{SANS};fill:{FG}}}
.m{{font-family:{MONO};fill:{MU};font-size:10.5px;letter-spacing:2px}}
.r path{{fill:{BG};stroke:{FG};stroke-width:1.15;stroke-linejoin:round}}
.scan{{animation:s 6.4s ease-in-out infinite}}
@keyframes s{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY({last - top + 10}px)}}}}
@media (prefers-reduced-motion:reduce){{.scan{{animation:none;opacity:0}}}}
</style>
<defs>
<linearGradient id="b" x1="0" x2="1"><stop offset="0" stop-color="{FG}" stop-opacity="0"/><stop offset=".5" stop-color="{FG}" stop-opacity=".5"/><stop offset="1" stop-color="{FG}" stop-opacity="0"/></linearGradient>
<filter id="gl" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<clipPath id="c"><rect x="{x0 + 1}" y="0" width="{x1 - x0 - 2}" height="{last + 1.5}"/></clipPath>
</defs>
<text x="420" y="24" text-anchor="middle" class="m">LAST {DAYS} DAYS · {total} COMMITS, ISSUES AND PRS · ONE LINE PER DAY</text>
<g class="r" clip-path="url(#c)">{rows}</g>
{labels}{ticks}<text x="{x1 + 14}" y="{last + 24}" class="m">IST</text>
<g class="scan"><rect x="0" y="{top - 6}" width="{W}" height="1" fill="url(#b)"/></g>
<text x="420" y="{H - 34}" text-anchor="middle" style="font-size:30px;font-weight:800;letter-spacing:14px"{glow}>ISHAN NERLEKAR</text>
<text x="420" y="{H - 8}" text-anchor="middle" class="m">SYSTEMS ENGINEER · EVAL INFRASTRUCTURE · MUMBAI</text>
</svg>'''


def impact(rows, theme):
    _, FG, MU, LN = THEMES[theme]
    total = sum(len(v) for _, v in rows)
    stats = [(AUDITED, "eval and RL grader libraries audited"),
             (str(total), f"issues and PRs filed in {len(rows)} repos"),
             (TB2, "Terminal-Bench 2.0 tasks found", "with lenient verifiers")]
    out = []
    for i, st in enumerate(stats):
        x = 40 + i * 270
        out.append(f'<text x="{x}" y="58" class="n">{st[0]}</text>' + "".join(f'<text x="{x}" y="{82 + j * 17}" class="l">{t}</text>' for j, t in enumerate(st[1:])))
    half, top, gap, bw = (len(rows) + 1) // 2, 148, 26, 92
    mx = max([len(v) for _, v in rows] + [1])
    for i, (repo, st) in enumerate(rows):
        col, r = divmod(i, half)
        x, y, n, o = 40 + col * 388, top + r * gap, len(st), st.count("open")
        out.append(f'<text x="{x}" y="{y}" class="r">{repo}</text><text x="{x + 250}" y="{y}" text-anchor="end" class="k">{n}</text>')
        out.append(f'<line x1="{x + 262}" y1="{y - 4}" x2="{x + 262 + bw}" y2="{y - 4}" stroke="{LN}" stroke-width="3" stroke-linecap="round"/>')
        out.append(f'<line x1="{x + 262}" y1="{y - 4}" x2="{x + 262 + bw * n / mx:.1f}" y2="{y - 4}" stroke="{MU}" stroke-width="3" stroke-linecap="round"/>')
        if o:
            out.append(f'<line x1="{x + 262}" y1="{y - 4}" x2="{x + 262 + bw * o / mx:.1f}" y2="{y - 4}" class="o" stroke-width="3" stroke-linecap="round" style="animation-delay:{i * .18 % 3:.2f}s"/>')
    H = top + half * gap + 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{H}" viewBox="0 0 840 {H}" role="img" aria-label="{AUDITED} grader libraries audited; {total} issues and pull requests filed in {len(rows)} open-source repos; {TB2} Terminal-Bench 2.0 tasks with lenient verifiers.">
<style>
text{{font-family:{SANS};fill:{FG}}} .n{{font-size:34px;font-weight:800;letter-spacing:-.5px}} .l{{font-size:13px;fill:{MU}}}
.r{{font-family:{MONO};font-size:11.5px;fill:{MU}}} .k{{font-family:{MONO};font-size:11.5px;font-weight:700}}
.o{{stroke:{FG};animation:p 3s ease-in-out infinite}}
@keyframes p{{0%,100%{{opacity:.5}}12%{{opacity:1}}}} @media (prefers-reduced-motion:reduce){{.o{{animation:none}}}}
</style>
{"".join(out)}<line x1="40" y1="{top - 30}" x2="800" y2="{top - 30}" stroke="{LN}"/>
</svg>'''


if __name__ == "__main__":
    today = datetime.now(IST).date()
    start = today - timedelta(days=DAYS - 1)
    byday, rows = activity(start), upstream()
    assert rows, "no upstream issues or PRs found; refusing to overwrite the images"
    for theme in THEMES:
        with open(os.path.join(OUT, f"hero-{theme}.svg"), "w") as f:
            f.write(hero(byday, start, theme))
        with open(os.path.join(OUT, f"impact-{theme}.svg"), "w") as f:
            f.write(impact(rows, theme))
    print(f"{sum(map(len, byday.values()))} events in {DAYS} days; {sum(len(v) for _, v in rows)} upstream in {len(rows)} repos")
