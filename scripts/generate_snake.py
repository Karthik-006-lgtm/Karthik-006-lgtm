"""
Generate a sleek, true animated Contribution Snake SVG (dark & light) from
Karthik-006-lgtm's real 53-week GitHub contribution calendar.

Features:
- Real 53x7 GitHub contribution cells (eaten cleanly as the snake slithers over them)
- True 11-segment tapering neon snake with glowing eyes on the head (cyan -> blue -> violet -> magenta)
- NO ugly progress bar at the bottom
- Works in GitHub Actions (using GITHUB_TOKEN) and locally (falling back to `gh auth token`)
"""

from __future__ import annotations

import json
import os
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
USERNAME = os.getenv("GITHUB_USERNAME", "Karthik-006-lgtm")
OUT_DIR = Path(os.getenv("SNAKE_OUT_DIR", str(ROOT / "dist")))
OUT_DIR.mkdir(parents=True, exist_ok=True)

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            contributionLevel
            date
          }
        }
      }
    }
  }
}
"""

DARK_LEVELS = {
    "NONE": "#161b22",
    "FIRST_QUARTILE": "#0e4429",
    "SECOND_QUARTILE": "#006d32",
    "THIRD_QUARTILE": "#26a641",
    "FOURTH_QUARTILE": "#39d353",
}

LIGHT_LEVELS = {
    "NONE": "#ebedf0",
    "FIRST_QUARTILE": "#9be9a8",
    "SECOND_QUARTILE": "#40c463",
    "THIRD_QUARTILE": "#30a14e",
    "FOURTH_QUARTILE": "#216e39",
}


def resolve_token() -> str:
    tok = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if tok:
        return tok.strip()
    res = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True)
    return res.stdout.strip()


def fetch_calendar() -> tuple[list[dict], int]:
    token = resolve_token()
    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": f"{USERNAME}-snake-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    cal = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return cal["weeks"], int(cal["totalContributions"])


def build_snake_svg(weeks: list[dict], total: int, dark: bool) -> str:
    cols = len(weeks)
    rows = 7
    cell = 13
    gap = 3
    step = cell + gap
    pad_x = 24
    pad_y = 22
    w = pad_x * 2 + cols * step - gap
    h = pad_y * 2 + rows * step - gap

    bg = "#0d1117" if dark else "#ffffff"
    border_col = "url(#bd)" if dark else "#d0d7de"
    levels = DARK_LEVELS if dark else LIGHT_LEVELS

    # True serpentine game path covering every row across all 53 weeks (horizontal zig-zag like classic Snake!)
    path_pts: list[tuple[int, int]] = []
    for r in range(rows):
        c_range = range(cols) if r % 2 == 0 else range(cols - 1, -1, -1)
        for c in c_range:
            path_pts.append((pad_x + c * step, pad_y + r * step))

    total_steps = len(path_pts)
    visit_index: dict[tuple[int, int], int] = {pt: i for i, pt in enumerate(path_pts)}
    dur = 26.0

    cell_rects = []
    for c, wk in enumerate(weeks):
        for r, day in enumerate(wk.get("contributionDays", [])):
            px = pad_x + c * step
            py = pad_y + r * step
            lvl = day.get("contributionLevel", "NONE")
            fill = levels.get(lvl, levels["NONE"])
            if lvl == "NONE":
                cell_rects.append(f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}"/>')
            else:
                v_idx = visit_index.get((px, py), 0)
                t_eat = max(0.01, min(0.97, v_idx / float(total_steps)))
                t_pre = max(0.005, t_eat - 0.004)
                none_fill = levels["NONE"]
                cell_rects.append(
                    f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2.5" fill="{fill}">'
                    f'<animate attributeName="fill" values="{fill};{fill};{none_fill};{none_fill};{fill}" '
                    f'keyTimes="0;{t_pre:.4f};{t_eat:.4f};0.985;1" dur="{dur}s" repeatCount="indefinite"/>'
                    f"</rect>"
                )

    # Sample every 2 steps for smooth continuous snake movement
    sampled = path_pts[::2]
    if sampled[-1] != path_pts[-1]:
        sampled.append(path_pts[-1])

    # 11-segment tapering neon snake (tail -> head)
    seg_specs = [
        (10, "#ff2e97", 5.5, 0.40),
        (9, "#f43f8e", 6.5, 0.50),
        (8, "#d946ef", 7.5, 0.60),
        (7, "#c084fc", 8.5, 0.70),
        (6, "#a855f7", 9.5, 0.78),
        (5, "#8b5cf6", 10.5, 0.85),
        (4, "#6366f1", 11.2, 0.90),
        (3, "#3b82f6", 11.8, 0.94),
        (2, "#22d3ee", 12.2, 0.97),
        (1, "#00f5ff", 12.6, 0.99),
    ]

    def anim_circle_or_rect(offset_steps: int, color: str, size: float, opacity: float, rx: float) -> str:
        xs = []
        ys = []
        d = (cell - size) / 2.0
        for i in range(len(sampled)):
            idx = max(0, i - offset_steps)
            x, y = sampled[idx]
            xs.append(f"{x + d:.1f}")
            ys.append(f"{y + d:.1f}")
        return (
            f'<rect x="{xs[0]}" y="{ys[0]}" width="{size:.1f}" height="{size:.1f}" rx="{rx:.1f}" fill="{color}" opacity="{opacity}">'
            f'<animate attributeName="x" values="{";".join(xs)}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{";".join(ys)}" dur="{dur}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    snake_parts = [anim_circle_or_rect(off, col, sz, op, sz * 0.42) for off, col, sz, op in seg_specs]

    # Snake Head (14x14 glowing rounded head + 2 crisp dark eyes)
    head_xs = [f"{x - 0.5:.1f}" for x, _ in sampled]
    head_ys = [f"{y - 0.5:.1f}" for _, y in sampled]
    eye1_xs = [f"{x + 4.2:.1f}" for x, _ in sampled]
    eye1_ys = [f"{y + 4.2:.1f}" for _, y in sampled]
    eye2_xs = [f"{x + 9.2:.1f}" for x, _ in sampled]
    eye2_ys = [f"{y + 4.2:.1f}" for _, y in sampled]

    head_svg = (
        f'<rect x="{head_xs[0]}" y="{head_ys[0]}" width="14" height="14" rx="5.5" fill="#00f5ff" filter="url(#sglow)">'
        f'<animate attributeName="x" values="{";".join(head_xs)}" dur="{dur}s" repeatCount="indefinite"/>'
        f'<animate attributeName="y" values="{";".join(head_ys)}" dur="{dur}s" repeatCount="indefinite"/>'
        f"</rect>"
        f'<circle cx="{eye1_xs[0]}" cy="{eye1_ys[0]}" r="1.5" fill="#050812">'
        f'<animate attributeName="cx" values="{";".join(eye1_xs)}" dur="{dur}s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{";".join(eye1_ys)}" dur="{dur}s" repeatCount="indefinite"/>'
        f"</circle>"
        f'<circle cx="{eye2_xs[0]}" cy="{eye2_ys[0]}" r="1.5" fill="#050812">'
        f'<animate attributeName="cx" values="{";".join(eye2_xs)}" dur="{dur}s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{";".join(eye2_ys)}" dur="{dur}s" repeatCount="indefinite"/>'
        f"</circle>"
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Karthikeyan V Contribution Snake ({total} contributions)">
  <title>Karthikeyan V — Contribution Snake ({total} contributions)</title>
  <defs>
    <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#00f5ff"/>
      <stop offset=".5" stop-color="#bc8cff"/>
      <stop offset="1" stop-color="#ff2e97"/>
    </linearGradient>
    <filter id="sglow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="12" fill="{bg}" stroke="{border_col}" stroke-width="1.5"/>
  {"".join(cell_rects)}
  {"".join(snake_parts)}
  {head_svg}
</svg>
"""


def main() -> None:
    weeks, total = fetch_calendar()
    (OUT_DIR / "github-snake-dark.svg").write_text(build_snake_svg(weeks, total, dark=True), encoding="utf-8")
    (OUT_DIR / "github-snake.svg").write_text(build_snake_svg(weeks, total, dark=False), encoding="utf-8")
    print(f"Generated clean Contribution Snake SVGs ({len(weeks)} weeks, {total} contributions) -> {OUT_DIR}")


if __name__ == "__main__":
    main()
