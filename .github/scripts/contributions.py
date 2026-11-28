"""Builds dist/contributions.svg: contributions in the last year, streaks and best day.

Runs in the snake workflow with GITHUB_TOKEN. Locally:
    GITHUB_TOKEN=$(gh auth token) python3 .github/scripts/contributions.py Thatblazerguy out.svg
"""
import json
import os
import sys
import urllib.request
from datetime import date, timedelta

user = sys.argv[1] if len(sys.argv) > 1 else os.environ["GITHUB_REPOSITORY_OWNER"]
out = sys.argv[2] if len(sys.argv) > 2 else "dist/contributions.svg"

query = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
} } }"""
req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": query, "variables": {"login": user}}).encode(),
    headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
)
cal = json.load(urllib.request.urlopen(req))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
days = [d for w in cal["weeks"] for d in w["contributionDays"]]
days.sort(key=lambda d: d["date"])
total = cal["totalContributions"]

longest = run = 0
for d in days:
    run = run + 1 if d["contributionCount"] else 0
    longest = max(longest, run)

# current streak: today may still be empty, so count back from yesterday in that case
current, i = 0, len(days) - 1
if i >= 0 and days[i]["contributionCount"] == 0:
    i -= 1
while i >= 0 and days[i]["contributionCount"]:
    current += 1
    i -= 1

best = max(days, key=lambda d: d["contributionCount"])


def fmt_date(s, year=False):
    dt = date.fromisoformat(s)
    return dt.strftime("%b %-d, %Y" if year else "%b %-d")


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


start, end = fmt_date(days[0]["date"], True), fmt_date(days[-1]["date"], True)

# Ink ramp, same as the other README cards
CARD, TEXT, SECOND, MUTED = "#11141C", "#EEF0F5", "#A3A9B8", "#7A8296"
HAIR = 'stroke="#EEF0F5" stroke-opacity=".08"'
SANS = "Geist, Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Geist Mono', 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

stats = [
    ("Longest streak", plural(longest, "day"), ""),
    ("Current streak", plural(current, "day"), ""),
    ("Best day", f"{best['contributionCount']:,}", fmt_date(best["date"]) if best["contributionCount"] else ""),
]
cols = []
for n, (label, value, note) in enumerate(stats):
    x = 640 + n * 176
    cols.append(
        f'<text x="{x}" y="56" class="sans" font-size="13" fill="{MUTED}">{label}</text>'
        f'<text x="{x}" y="100" class="mono" font-size="28" font-weight="500" fill="{TEXT}">{value}</text>'
        + (f'<text x="{x}" y="124" class="sans" font-size="13" fill="{MUTED}">{note}</text>' if note else "")
    )

W, H = 1200, 168
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{total:,} contributions in the last year">
<title>{total:,} contributions in the last year</title>
<style>.sans {{ font-family: {SANS}; }} .mono {{ font-family: {MONO}; font-variant-numeric: tabular-nums; }}</style>
<rect width="{W}" height="{H}" rx="20" fill="{CARD}"/>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="19.5" fill="none" {HAIR}/>
<text x="54" y="112" class="mono" font-size="56" font-weight="500" letter-spacing="-1.5" fill="{TEXT}">{total:,}</text>
<text x="56" y="140" class="sans" font-size="14" fill="{SECOND}">contributions in the last year</text>
<text x="56" y="56" class="sans" font-size="13" fill="{MUTED}">{start} to {end}</text>
<line x1="600.5" y1="40" x2="600.5" y2="{H-40}" {HAIR}/>
{''.join(cols)}
</svg>
"""
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
open(out, "w").write(svg)
print(f"{total} contributions, longest {longest}, current {current}, best {best['contributionCount']} on {best['date']}")
