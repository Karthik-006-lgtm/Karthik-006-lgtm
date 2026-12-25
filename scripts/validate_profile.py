"""
Validate profile data integrity, SVG XML syntax, local asset references,
and README links. Exits with code 1 if any check fails.
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []


def check_json(path: Path, required_keys: list[str]) -> dict | None:
    if not path.exists():
        ERRORS.append(f"Missing required JSON file: {path.relative_to(ROOT)}")
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        ERRORS.append(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return None
    for k in required_keys:
        if k not in data:
            ERRORS.append(f"Missing key '{k}' in {path.relative_to(ROOT)}")
    return data


def check_svgs() -> None:
    svgs = list((ROOT / "assets").rglob("*.svg"))
    if not svgs:
        ERRORS.append("No SVG files found under assets/")
        return
    for svg_path in svgs:
        text = svg_path.read_text(encoding="utf-8")
        if not text.strip():
            ERRORS.append(f"Empty SVG file: {svg_path.relative_to(ROOT)}")
            continue
        try:
            ET.fromstring(text)
        except ET.ParseError as exc:
            ERRORS.append(f"Malformed SVG XML in {svg_path.relative_to(ROOT)}: {exc}")
        if re.search(r"<image[^>]+href=[\"']https?://", text, re.IGNORECASE):
            ERRORS.append(f"External <image href> forbidden for GitHub camo in {svg_path.relative_to(ROOT)}")


def check_readme() -> None:
    readme = ROOT / "README.md"
    if not readme.exists():
        ERRORS.append("Missing README.md")
        return
    text = readme.read_text(encoding="utf-8")
    if "Karthik-006-Igtm" in text:
        ERRORS.append("Found broken username typo 'Karthik-006-Igtm' in README.md")

    # Verify all local src="..." and markdown ![](...) targets exist
    src_refs = re.findall(r'src=["\']([^"\']+)["\']', text)
    md_refs = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', text)
    for ref in set(src_refs + md_refs):
        if ref.startswith(("http://", "https://", "data:")):
            continue
        clean = ref.split("?")[0].split("#")[0]
        target = ROOT / clean
        if not target.exists() or target.stat().st_size == 0:
            ERRORS.append(f"Broken or empty local asset referenced in README.md: {ref}")


def check_portraits() -> None:
    for rel in [
        "assets/portrait/karthik-source.jpg",
        "assets/portrait/karthik-pixel-crt.png",
        "assets/portrait/karthik-original.jpg",
    ]:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size < 10_000:
            ERRORS.append(f"Missing or suspiciously small portrait file: {rel}")

    meta = check_json(
        ROOT / "assets" / "portrait" / "portrait-meta.json",
        ["engine", "output_size", "original_size", "mean_rgb_diff_vs_original", "color_distribution_pct"],
    )
    if meta:
        ow, oh = meta.get("output_size", [0, 0])
        if ow < 800 or oh < 800:
            ERRORS.append(f"Pixel-ASCII portrait resolution too low: {ow}x{oh} (min 800x800)")
        diff = float(meta.get("mean_rgb_diff_vs_original", 0))
        if diff < 40.0:
            ERRORS.append(
                f"Pixel-ASCII portrait too close to original photo (mean RGB diff={diff}); expected genuine ASCII transformation"
            )
        dist = meta.get("color_distribution_pct", {})
        active_colors = [k for k, v in dist.items() if float(v) >= 2.0]
        if len(active_colors) < 4:
            ERRORS.append(f"Portrait lacks multi-colour diversity: active colours >=2% are {active_colors}")
        max_pct = max((float(v) for v in dist.values()), default=100.0)
        if max_pct > 65.0:
            ERRORS.append(f"Portrait is too monochrome (single colour dominates at {max_pct}%)")

    # Verify site portrait toggle wiring & reduced-motion support
    site_html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    site_css = (ROOT / "site" / "styles.css").read_text(encoding="utf-8")
    if 'data-pixel="../assets/portrait/karthik-pixel-crt.png"' not in site_html:
        ERRORS.append("site/index.html missing data-pixel attribute for Pixel-CRT portrait")
    if 'data-original="../assets/portrait/karthik-original.jpg"' not in site_html:
        ERRORS.append("site/index.html missing data-original attribute for HD Original portrait")
    if "prefers-reduced-motion" not in site_css:
        ERRORS.append("site/styles.css missing prefers-reduced-motion media query")


def main() -> None:
    projects = check_json(ROOT / "data" / "projects.json", ["username", "generated_at", "count", "projects"])
    if projects and projects.get("count", 0) < 1:
        ERRORS.append("data/projects.json contains 0 projects")

    check_json(
        ROOT / "data" / "profile-stats.json",
        ["username", "public_repos", "top_languages", "contributions", "generated_at"],
    )
    check_portraits()
    check_svgs()
    check_readme()

    if ERRORS:
        print("VALIDATION FAILED:")
        for e in ERRORS:
            print(f"  - {e}")
        sys.exit(1)

    print("ALL PROFILE VALIDATIONS PASSED.")


if __name__ == "__main__":
    main()
