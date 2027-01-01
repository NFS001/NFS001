"""Render the rolling 12-week public contribution total."""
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
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="236" height="26" viewBox="0 0 236 26">
<title>{total} contributions in the last 12 weeks</title>
<path fill="#241a40" d="M3 0H233V3H236V23H233V26H3V23H0V3H3Z"/>
<text x="118" y="17" text-anchor="middle" font-family="monospace" font-weight="bold" font-size="12" fill="#fff1ae">{total} contributions<tspan fill="#ffa5ad"> &#183; last 12 weeks</tspan></text>
</svg>
"""
target = Path(__file__).resolve().parents[1] / "assets/loop/activity.svg"
target.write_bytes(svg.encode())
print(total, end)
