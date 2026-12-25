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
    for rel in ["assets/portrait/karthik-pixel-crt.png", "assets/portrait/karthik-original.jpg"]:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size < 10_000:
            ERRORS.append(f"Missing or suspiciously small portrait file: {rel}")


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
