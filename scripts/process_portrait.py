"""
Lamiakajal-Grade Rainbow-Neon Ink-Sketch ASCII Portrait Engine for Karthik-006-lgtm.

Uses the clean 10-character structural ASCII ramp (" .:-=+*#%@") with inverted
ink-sketch luminance mapping (dark hair, glasses, eyes, eyebrows, moustache & contours
map to dense @%#*; bright skin maps to clean .:-=+; outdoor sky/ocean removed cleanly)
and a smooth flowing diagonal multi-colour neon gradient.

Outputs:
1. assets/portrait/karthik-original.jpg     — Crisp 800x800 HD original portrait fallback
2. assets/portrait/karthik-pixel-crt.png    — Crisp 960x960 rainbow-neon ASCII raster portrait
3. assets/portrait/karthik-ascii-lines.json — Exact vector ASCII rows for animated hero & portrait SVGs
4. assets/portrait/portrait-meta.json       — Automated QA telemetry
"""

from __future__ import annotations

from collections import deque
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PORTRAIT_DIR = ROOT / "assets" / "portrait"
PORTRAIT_DIR.mkdir(parents=True, exist_ok=True)

# Clean 10-char structural ASCII ramp (exact style of lamiakajal/lamiakajal — zero noisy letters!)
ASCII_RAMP = " .:-=+*#%@"

# Smooth rainbow-neon palette stops (matching lamiakajal's glowing spectrum + pixel-neon cyan/magenta)
RAINBOW_STOPS = [
    (0.00, (0, 245, 255)),     # Electric Cyan
    (0.18, (88, 166, 255)),    # Neon Blue
    (0.36, (188, 140, 255)),   # Electric Violet
    (0.54, (255, 95, 162)),    # Magenta / Hot Pink
    (0.72, (255, 195, 113)),   # Warm Amber / Peach
    (0.86, (126, 231, 135)),   # Controlled Emerald Green
    (1.00, (0, 245, 255)),     # Electric Cyan
]

COL_BG = (13, 17, 23)  # #0d1117 exact GitHub dark surface


def sample_rainbow(t: float) -> tuple[int, int, int]:
    t = t % 1.0
    for i in range(len(RAINBOW_STOPS) - 1):
        t0, c0 = RAINBOW_STOPS[i]
        t1, c1 = RAINBOW_STOPS[i + 1]
        if t0 <= t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            return (
                int(c0[0] + (c1[0] - c0[0]) * u),
                int(c0[1] + (c1[1] - c0[1]) * u),
                int(c0[2] + (c1[2] - c0[2]) * u),
            )
    return RAINBOW_STOPS[0][1]


def classify_neon_bucket(r: int, g: int, b: int) -> str:
    if r >= 180 and g >= 135 and b <= 145:
        return "amber"
    if r >= 175 and b >= 115 and g <= 135:
        return "magenta"
    if g >= 165 and b >= 170 and r <= 125:
        return "cyan"
    if g >= 160 and g > b + 15 and r <= 155:
        return "emerald"
    if r >= 110 and b >= 160 and g <= 155:
        return "violet"
    return "blue"


def load_mono_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\consolab.ttf",
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\lucon.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def crop_head_and_shoulders(img: Image.Image, out_size: int = 800) -> Image.Image:
    """Frame Karthik's head, hair, glasses, moustache, and shoulders cleanly in a 1:1 square."""
    w, h = img.size
    side = int(min(w, h) * 0.72)
    cx = int(w * 0.43)
    cy = int(h * 0.46)
    left = max(0, min(w - side, cx - side // 2))
    top = max(0, min(h - side, cy - side // 2))
    return img.crop((left, top, left + side, top + side)).resize((out_size, out_size), Image.Resampling.LANCZOS)


def build_foreground_mask(rgb_grid: Image.Image) -> list[list[bool]]:
    """
    Border-connected flood-fill to cleanly remove outdoor sky/ocean/bright wall
    while keeping Karthik's exact hair curls, ears, face, glasses, neck, and shirt.
    Returns True for foreground (subject), False for background.
    """
    cols, rows = rgb_grid.size
    px = rgb_grid.load()
    is_bg = [[False] * cols for _ in range(rows)]
    q: deque[tuple[int, int]] = deque()

    def looks_like_bg(x: int, y: int) -> bool:
        r, g, b = px[x, y]
        lum = 0.299 * r + 0.587 * g + 0.114 * b
        ny = y / float(rows - 1)
        nx = x / float(cols - 1)
        # Never mask dark hair/glasses/eyes or warm skin/shirt
        if lum < 74:
            return False
        if (r > g + 10) and (r > b + 16):
            return False
        if ny > 0.76 and 0.12 < nx < 0.88:
            return False
        cool_sky = (b >= r - 6) and (g >= r - 10) and (lum > 76)
        bright_wall = (lum > 182) and (abs(r - b) < 28)
        top_pole = (ny < 0.19) and (lum > 68)
        return cool_sky or bright_wall or top_pole

    for x in range(cols):
        if looks_like_bg(x, 0):
            is_bg[0][x] = True
            q.append((x, 0))
    for y in range(int(rows * 0.86)):
        for x in (0, cols - 1):
            if not is_bg[y][x] and looks_like_bg(x, y):
                is_bg[y][x] = True
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < cols and 0 <= ny < rows and not is_bg[ny][nx]:
                if looks_like_bg(nx, ny):
                    is_bg[ny][nx] = True
                    q.append((nx, ny))

    return [[not is_bg[y][x] for x in range(cols)] for y in range(rows)]


def generate_ascii_matrix(cropped: Image.Image, cols: int, rows: int) -> list[str]:
    """
    Generate an inverted ink-sketch ASCII matrix using ONLY ' .:-=+*#%@'
    (exact same crisp visual technique as lamiakajal/lamiakajal!).
    Dark hair, glasses frames, eyes, eyebrows, moustache & collar folds -> @%#*
    Midtone face shading & shirt -> +=-:
    Brightest skin highlights -> . (clean readable face contours!)
    Background sky/ocean -> space ' '
    """
    enhanced = ImageEnhance.Contrast(cropped).enhance(1.22)
    enhanced = ImageEnhance.Sharpness(enhanced).enhance(1.35)

    rgb_grid = enhanced.resize((cols, rows), Image.Resampling.BILINEAR).convert("RGB")
    gray_hi = enhanced.convert("L")
    edges_hi = ImageEnhance.Contrast(gray_hi.filter(ImageFilter.FIND_EDGES)).enhance(1.5)

    gray_grid = gray_hi.resize((cols, rows), Image.Resampling.BILINEAR)
    edge_grid = edges_hi.resize((cols, rows), Image.Resampling.BILINEAR)

    fg_mask = build_foreground_mask(rgb_grid)
    gray_px = gray_grid.load()
    edge_px = edge_grid.load()

    # Percentile bounds on subject pixels ONLY
    subj_lums = sorted(
        gray_px[x, y] / 255.0
        for y in range(rows)
        for x in range(cols)
        if fg_mask[y][x]
    )
    lo = subj_lums[int(len(subj_lums) * 0.02)] if subj_lums else 0.05
    hi = subj_lums[int(len(subj_lums) * 0.98)] if subj_lums else 0.95
    span = max(0.25, hi - lo)

    ramp_len = len(ASCII_RAMP)
    lines: list[str] = []

    for y in range(rows):
        row_chars: list[str] = []
        for x in range(cols):
            if not fg_mask[y][x]:
                row_chars.append(" ")
                continue
            raw_lum = gray_px[x, y] / 255.0
            norm_lum = max(0.0, min(1.0, (raw_lum - lo) / span))
            edge = edge_px[x, y] / 255.0

            # Inverted ink-sketch density: dark features (hair, glasses, eyes, moustache) = dense @%#*
            # Bright skin = light . : - = so the face reads with crystal-clear photographic likeness!
            ink = (1.0 - norm_lum) ** 0.92
            ink = min(1.0, ink * 0.92 + edge * 0.22)
            # Keep every subject pixel at least '.' (index 1) so the silhouette stays continuous
            idx = max(1, min(ramp_len - 1, int(ink * (ramp_len - 1))))
            row_chars.append(ASCII_RAMP[idx])
        lines.append("".join(row_chars))

    return lines


def render_raster_rainbow_ascii(lines: list[str]) -> tuple[Image.Image, dict]:
    """Render the clean rainbow-neon ASCII matrix into a razor-sharp 960x960 PNG."""
    rows = len(lines)
    cols = len(lines[0]) if rows else 0
    cell_w, cell_h = 8, 12
    canvas_w = 960
    canvas_h = 960

    glyph_layer = Image.new("RGB", (canvas_w, canvas_h), COL_BG)
    draw = ImageDraw.Draw(glyph_layer)
    font = load_mono_font(size=12)

    off_x = (canvas_w - cols * cell_w) // 2
    off_y = (canvas_h - rows * cell_h) // 2

    color_buckets = {"cyan": 0, "blue": 0, "violet": 0, "magenta": 0, "emerald": 0, "amber": 0}
    non_empty = 0

    for r_idx, line in enumerate(lines):
        ny = r_idx / float(max(1, rows - 1))
        y = off_y + r_idx * cell_h
        for c_idx, ch in enumerate(line):
            if ch == " ":
                continue
            nx = c_idx / float(max(1, cols - 1))
            x = off_x + c_idx * cell_w
            # Smooth diagonal rainbow gradient across the entire portrait (exact lamiakajal flow!)
            phase = 0.62 * nx + 0.52 * ny
            color = sample_rainbow(phase)
            draw.text((x, y), ch, fill=color, font=font)
            non_empty += 1
            color_buckets[classify_neon_bucket(*color)] += 1

    # Subtle phosphor glow behind sharp vector-like characters (zero blur on glyphs!)
    bloom = glyph_layer.filter(ImageFilter.GaussianBlur(radius=1.6))
    bloom = ImageEnhance.Brightness(bloom).enhance(0.35)
    composed = ImageChops.add(glyph_layer, bloom).convert("RGBA")

    # Fine subtle CRT scanlines (every 3px)
    crt = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    cdraw = ImageDraw.Draw(crt)
    for y in range(0, canvas_h, 3):
        cdraw.line([(0, y), (canvas_w, y)], fill=(6, 9, 18, 42), width=1)
    composed = Image.alpha_composite(composed, crt)

    # Clean neon bezel & stepped pixel corners
    bdraw = ImageDraw.Draw(composed)
    bdraw.rectangle([0, 0, canvas_w - 1, canvas_h - 1], outline=(13, 17, 23, 255), width=6)
    bdraw.rectangle([6, 6, canvas_w - 7, canvas_h - 7], outline=(88, 166, 255, 190), width=2)
    br, th = 34, 4
    bdraw.rectangle([5, 5, 5 + br, 5 + th], fill=(0, 245, 255, 255))
    bdraw.rectangle([5, 5, 5 + th, 5 + br], fill=(0, 245, 255, 255))
    bdraw.rectangle([canvas_w - 6 - br, 5, canvas_w - 6, 5 + th], fill=(255, 46, 151, 255))
    bdraw.rectangle([canvas_w - 6 - th, 5, canvas_w - 6, 5 + br], fill=(255, 46, 151, 255))
    bdraw.rectangle([5, canvas_h - 6 - th, 5 + br, canvas_h - 6], fill=(188, 140, 255, 255))
    bdraw.rectangle([5, canvas_h - 6 - br, 5 + th, canvas_h - 6], fill=(188, 140, 255, 255))
    bdraw.rectangle([canvas_w - 6 - br, canvas_h - 6 - th, canvas_w - 6, canvas_h - 6], fill=(0, 245, 255, 255))
    bdraw.rectangle([canvas_w - 6 - th, canvas_h - 6 - br, canvas_w - 6, canvas_h - 6], fill=(0, 245, 255, 255))

    final_img = composed.convert("RGB")
    total_c = max(1, non_empty)
    meta = {
        "engine": "lamiakajal-rainbow-ink-ascii-v3",
        "grid_cols": cols,
        "grid_rows": rows,
        "output_size": [canvas_w, canvas_h],
        "non_empty_glyphs": non_empty,
        "color_distribution_pct": {k: round((v / total_c) * 100.0, 2) for k, v in color_buckets.items()},
    }
    return final_img, meta


def main() -> None:
    src_path = PORTRAIT_DIR / "karthik-source.jpg"
    if not src_path.exists():
        raise FileNotFoundError(f"Authentic source photograph missing: {src_path}")

    raw = ImageOps.exif_transpose(Image.open(src_path)).convert("RGB")
    cropped = crop_head_and_shoulders(raw, out_size=800)

    original_out = PORTRAIT_DIR / "karthik-original.jpg"
    cropped.save(original_out, format="JPEG", quality=93, optimize=True)

    # Generate high-clarity clean ASCII matrices:
    # 1. For 960x960 raster PNG + standalone SVG showcase (116 cols x 76 rows)
    # 2. For Hero left-column portrait (112 cols x 72 rows)
    showcase_lines = generate_ascii_matrix(cropped, cols=116, rows=76)
    hero_lines = generate_ascii_matrix(cropped, cols=112, rows=72)

    (PORTRAIT_DIR / "karthik-ascii-lines.json").write_text(
        json.dumps({"hero": hero_lines, "showcase": showcase_lines}, indent=2) + "\n",
        encoding="utf-8",
    )

    raster_img, meta = render_raster_rainbow_ascii(showcase_lines)
    pixel_out = PORTRAIT_DIR / "karthik-pixel-crt.png"
    raster_img.save(pixel_out, format="PNG", optimize=True)

    # Measure mean RGB diff vs original
    orig_cmp = cropped.resize(raster_img.size, Image.Resampling.BILINEAR)
    diff = ImageChops.difference(raster_img, orig_cmp)
    hist = diff.histogram()
    total_pixels = raster_img.size[0] * raster_img.size[1] * 3
    mean_diff = sum((i % 256) * count for i, count in enumerate(hist)) / float(total_pixels)
    meta["mean_rgb_diff_vs_original"] = round(mean_diff, 2)
    meta["original_size"] = list(cropped.size)

    (PORTRAIT_DIR / "portrait-meta.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    print(f"Saved HD original: {original_out}")
    print(f"Saved Rainbow-ASCII portrait: {pixel_out}")
    print(f"Mean RGB diff vs original: {meta['mean_rgb_diff_vs_original']}")
    print(f"Neon colour distribution (%): {meta['color_distribution_pct']}")


if __name__ == "__main__":
    main()
