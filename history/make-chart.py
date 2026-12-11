#!/usr/bin/env python3
"""Draw history/size.svg from history/size.tsv: CLAUDE.md word count at every commit."""
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = []
for line in (HERE / "size.tsv").read_text().splitlines()[1:]:
    d, words = line.split("\t")[0], line.split("\t")[2]
    rows.append((date.fromisoformat(d), int(words)))

W, H = 760, 340
L, R, T, B = 56, 72, 84, 40
x0, x1 = date(2026, 1, 1), date(2026, 12, 31)
YMAX = 3500


def x(d):
    return L + (d - x0).days / (x1 - x0).days * (W - L - R)


def y(v):
    return T + (1 - v / YMAX) * (H - T - B)


# Step-after path: the file keeps its size until the next commit changes it.
pts = []
for i, (d, v) in enumerate(rows):
    if i:
        pts.append((x(d), y(rows[i - 1][1])))
    pts.append((x(d), y(v)))
path_d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)

grid = []
for v in range(0, YMAX + 1, 1000):
    grid.append(
        f'<line class="grid" x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}"/>'
        f'<text class="axis" x="{L - 8}" y="{y(v) + 4:.1f}" text-anchor="end">{v:,}</text>'
    )
months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
ticks = [
    f'<text class="axis" x="{x(date(2026, m + 1, 15)):.1f}" y="{H - B + 18}" text-anchor="middle">{name}</text>'
    for m, name in enumerate(months)
]

# The three cuts, each labelled at its own drop.
notes = [
    (date(2026, 2, 24), 1630, "Personas move to skills", "start"),
    (date(2026, 8, 24), 1912, "Agent system rebuilt", "middle"),
    (date(2026, 12, 7), 3210, "Trimmed to Anthropic's guidance", "end"),
]
ann = []
for d, v, label, anchor in notes:
    px, py = x(d), y(v)
    ann.append(
        f'<line class="lead" x1="{px:.1f}" x2="{px:.1f}" y1="{py - 6:.1f}" y2="{py - 22:.1f}"/>'
        f'<text class="note" x="{px + (4 if anchor == "start" else -4 if anchor == "end" else 0):.1f}" '
        f'y="{py - 27:.1f}" text-anchor="{anchor}">{label}</text>'
    )

last_d, last_v = rows[-1]
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img"
 aria-labelledby="t d">
<title id="t">CLAUDE.md word count at each of {len(rows)} commits, 2026</title>
<desc id="d">Grows from {rows[0][1]} words in January to a peak of {max(v for _, v in rows):,} in December,
with three large cuts: February 24, August 24 and December 7. Now {last_v:,} words. Data: history/size.tsv.</desc>
<style>
  .bg {{ fill: #ffffff; }} .title {{ fill: #191919; font: 600 15px system-ui, sans-serif; }}
  .sub, .axis {{ fill: #666666; font: 12px system-ui, sans-serif; }}
  .note {{ fill: #191919; font: 12px system-ui, sans-serif; }}
  .grid {{ stroke: #e6e6e6; stroke-width: 1; }} .lead {{ stroke: #999999; stroke-width: 1; }}
  .budget {{ stroke: #999999; stroke-width: 1; stroke-dasharray: 4 4; }}
  .series {{ fill: none; stroke: #257de0; stroke-width: 2; stroke-linejoin: round; }}
  .dot {{ fill: #257de0; stroke: #ffffff; stroke-width: 2; }}
  @media (prefers-color-scheme: dark) {{
    .bg {{ fill: #191919; }} .title, .note {{ fill: #efefef; }} .sub, .axis {{ fill: #9c9c9c; }}
    .grid {{ stroke: #333333; }} .lead, .budget {{ stroke: #777777; }}
    .series {{ stroke: #338ced; }} .dot {{ fill: #338ced; stroke: #191919; }}
  }}
</style>
<rect class="bg" width="{W}" height="{H}" rx="8"/>
<text class="title" x="{L}" y="24">CLAUDE.md word count at each of {len(rows)} commits, 2026</text>
<text class="sub" x="{L}" y="42">Counted with wc -w on every version in git history. Dashed line: the 2,000-word budget the file now states.</text>
{''.join(grid)}
<line class="budget" x1="{L}" x2="{W - R}" y1="{y(2000):.1f}" y2="{y(2000):.1f}"/>
{''.join(ticks)}
<path class="series" d="{path_d}"/>
{''.join(ann)}
<circle class="dot" cx="{x(last_d):.1f}" cy="{y(last_v):.1f}" r="4"/>
<text class="note" x="{x(last_d) + 9:.1f}" y="{y(last_v) + 4:.1f}" text-anchor="start">{last_v:,} now</text>
</svg>
"""
(HERE / "size.svg").write_text(svg)
print(f"wrote size.svg from {len(rows)} commits")
