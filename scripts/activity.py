"""Turn a public GitHub contribution calendar into a compact weekly chart."""
import json
import sys
from pathlib import Path

activity = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]
calendar = activity["contributionCalendar"]
weeks = [sum(day["contributionCount"] for day in week["contributionDays"])
         for week in calendar["weeks"]]
peak = max(weeks)
if not peak or len(weeks) < 52:
    sys.exit("Incomplete contribution calendar")

bars = []
for i, count in enumerate(weeks):
    height = max(2, round(24 * (count / peak) ** 0.5))
    opacity = "1" if count else ".25"
    bars.append(f'<rect x="{4*i}" y="{24-height}" width="3" height="{height}" opacity="{opacity}"/>')
chart = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {4*len(weeks)} 24" fill="#5087c9">\n'
Path("assets/activity.svg").write_text(chart + "\n".join(bars) + "\n</svg>\n")

readme = Path("README.md")
before, rest = readme.read_text().split("<!-- activity -->")
_, after = rest.split("<!-- /activity -->")
readme.write_text(f'''{before}<!-- activity -->
<img src="assets/activity.svg" width="100" alt="Weekly GitHub contributions">  <sub>{calendar["totalContributions"]:,} contributions · {activity["totalPullRequestContributions"]:,} PRs · past year</sub>
<!-- /activity -->{after}''')
