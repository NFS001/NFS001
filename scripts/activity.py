"""Render 84 public calendar days, oldest column first, newest day bottom right."""
from datetime import date, timedelta
from pathlib import Path
import re
from urllib.request import urlopen

url = "https://github.com/users/NFS001/contributions"
with urlopen(url, timeout=30) as response:
    html = response.read().decode()
counts = dict(re.findall(r'<tool-tip [^>]*for="(contribution-day-component-[^"]+)"[^>]*>\s*(No|[\d,]+) contributions? on ', html))
days = {}
for cell in re.findall(r'<td [^>]*data-date=[^>]*>', html):
    attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', cell))
    count = counts[attrs["id"]]
    days[date.fromisoformat(attrs["data-date"])] = 0 if count == "No" else int(count.replace(",", ""))
end = max(days)
values = [days[end - timedelta(days=i)] for i in reversed(range(84))]
total = sum(values)
colors = ["#463965", "#9963ae", "#ee7390", "#ffac64", "#fff1ae"]
svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="80" viewBox="0 0 420 80">
<title>{total} GitHub contributions in 12 weeks ending {end}</title>
<path fill="#241a40" d="M5 0H415V5H420V75H415V80H5V75H0V5H5Z"/>
<path fill="#ffac64" d="M0 5H5V75H0Z"/>
<g font-family="monospace" font-weight="bold">
<text x="18" y="35" font-size="23" fill="#fff1ae">{total} contributions</text>
<text x="19" y="62" font-size="17" fill="#ffa5ad">LAST 12 WEEKS</text>
</g>"""]
for i, n in enumerate(values):
    level = sum(n >= t for t in (1, 3, 6, 10))
    svg.append(f'<rect x="{295+i//7*9}" y="{9+i%7*9}" width="7" height="7" fill="{colors[level]}"/>')
svg.append("</svg>")
target = Path(__file__).resolve().parents[1] / "assets/loop/activity.svg"
target.write_bytes(("\n".join(svg) + "\n").encode())
print(total, end)
