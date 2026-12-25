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
    """Frame Karthik's studio portrait cleanly in a 1:1 square preserving full head, glasses, suit & tie."""
    w, h = img.size
    # Studio portrait is centered; pad horizontally with pure white if needed to fit full shoulders + tie cleanly
    side = min(w, h)
    # Center horizontally, slightly biased toward top to keep full hair + tie knot + suit lapels
    left = max(0, (w - side) // 2)
    top = max(0, int((h - side) * 0.22))
    cropped = img.crop((left, top, left + side, top + side))
    return cropped.resize((out_size, out_size), Image.Resampling.LANCZOS)


def build_foreground_mask(rgb_grid: Image.Image) -> list[list[bool]]:
    """
    Border-connected flood-fill to cleanly remove the pure-white studio background
    while keeping Karthik's hair, ears, face, glasses, white shirt collar (enclosed by suit/neck!),
    red tie, and dark suit blazer 100% intact.
    """
    cols, rows = rgb_grid.size
    px = rgb_grid.load()
    is_bg = [[False] * cols for _ in range(rows)]
    q: deque[tuple[int, int]] = deque()

    def looks_like_bg(x: int, y: int) -> bool:
        r, g, b = px[x, y]
        # Pure-white / near-white studio backdrop connected to image border
        return r >= 228 and g >= 228 and b >= 228

    for x in range(cols):
        if looks_like_bg(x, 0):
            is_bg[0][x] = True
            q.append((x, 0))
    for y in range(rows):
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
    High-definition POSITIVE-LUMINANCE ASCII portrait using ONLY ' .:-=+*#%@'.
    On a dark #0d1117 terminal, positive luminance matches how human vision reads real photos:
    - Illuminated facial skin (forehead, cheeks, nose bridge, chin, ears, collar) -> dense glowing @%#*+
    - Dark facial features (eyes, pupils, eyebrows, glasses frames, nostrils, moustache, mouth) -> crisp dark cutouts ( .:)
    - Dark hair & suit -> subtle textured silhouette (:-=) with bright glowing edge contours so the face is the unmistakable HD centerpiece!
    """
    sharp = cropped.filter(ImageFilter.UnsharpMask(radius=2.6, percent=250, threshold=1))
    enhanced = ImageEnhance.Contrast(sharp).enhance(1.26)

    rgb_grid = enhanced.resize((cols, rows), Image.Resampling.BILINEAR).convert("RGB")
    gray_hi = enhanced.convert("L")
    edges_hi = ImageEnhance.Contrast(gray_hi.filter(ImageFilter.FIND_EDGES)).enhance(1.7)

    gray_grid = gray_hi.resize((cols, rows), Image.Resampling.BILINEAR)
    edge_grid = edges_hi.resize((cols, rows), Image.Resampling.BILINEAR)

    fg_mask = build_foreground_mask(rgb_grid)
    gray_px = gray_grid.load()
    edge_px = edge_grid.load()

    # Dedicated face-region luminance percentiles for maximum photographic clarity on face
    face_lums = sorted(
        gray_px[x, y] / 255.0
        for y in range(int(rows * 0.20), int(rows * 0.72))
        for x in range(int(cols * 0.24), int(cols * 0.76))
        if fg_mask[y][x]
    )
    f_lo = face_lums[int(len(face_lums) * 0.05)] if face_lums else 0.12
    f_hi = face_lums[int(len(face_lums) * 0.96)] if face_lums else 0.85
    f_span = max(0.22, f_hi - f_lo)

    ramp_len = len(ASCII_RAMP)
    lines: list[str] = []

    for y in range(rows):
        ny = y / float(max(1, rows - 1))
        row_chars: list[str] = []
        for x in range(cols):
            if not fg_mask[y][x]:
                row_chars.append(" ")
                continue
            nx = x / float(max(1, cols - 1))
            raw_lum = gray_px[x, y] / 255.0
            edge = edge_px[x, y] / 255.0

            # Smooth face mask centered on Karthik's face
            fx = max(0.0, 1.0 - abs(nx - 0.50) / 0.28)
            fy = max(0.0, 1.0 - abs(ny - 0.46) / 0.28)
            face_w = min(1.0, (fx * fy) * 2.4)

            if face_w > 0.35:
                # POSITIVE LUMINANCE on face: bright skin = dense @%#*+, dark eyes/glasses/moustache/eyebrows = crisp dark cutouts!
                fn = max(0.0, min(1.0, (raw_lum - f_lo) / f_span))
                # Crisp photographic curve + subtle dark-feature edge deepening so eyes, glasses, nose & moustache are ultra-clear
                pos = fn ** 1.24
                if fn < 0.42:
                    pos = max(0.0, pos - edge * 0.22)
                density = pos * 0.98
                idx = max(0, min(ramp_len - 1, int(density * (ramp_len - 1))))
                row_chars.append(ASCII_RAMP[idx])
            else:
                # Hair, white shirt collar, red tie, and black suit:
                # Bright collar & tie glow cleanly; black hair & suit get clean structured silhouette + glowing edges
                if raw_lum > 0.35:
                    density = min(1.0, raw_lum * 0.95)
                else:
                    density = min(0.58, 0.16 + raw_lum * 0.85 + edge * 0.42)

                # Soft organic vignette fade along bottom & outer shoulders so the portrait blends naturally
                # into the dark background (eliminating the harsh passport-photo square cut!)
                bottom_fade = 1.0 if ny < 0.78 else max(0.0, 1.0 - ((ny - 0.78) / 0.22) ** 1.35)
                side_dist = abs(nx - 0.50) * 2.0  # 0 at center, 1 at left/right edge
                side_fade = 1.0 if (ny < 0.62 or side_dist < 0.62) else max(0.0, 1.0 - ((side_dist - 0.62) / 0.38) ** 1.4)
                fade = bottom_fade * side_fade
                density *= fade
                if density < 0.08:
                    row_chars.append(" ")
                else:
                    idx = max(1, min(ramp_len - 1, int(density * (ramp_len - 1))))
                    row_chars.append(ASCII_RAMP[idx])
        lines.append("".join(row_chars))

    return lines


def render_raster_rainbow_ascii(lines: list[str]) -> tuple[Image.Image, dict]:
    """Render the high-resolution rainbow-neon ASCII matrix into a razor-sharp 960x960 PNG."""
    rows = len(lines)
    cols = len(lines[0]) if rows else 0
    cell_w, cell_h = 6, 9
    canvas_w = 960
    canvas_h = 960

    glyph_layer = Image.new("RGB", (canvas_w, canvas_h), COL_BG)
    draw = ImageDraw.Draw(glyph_layer)
    font = load_mono_font(size=9)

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
            phase = 0.62 * nx + 0.52 * ny
            color = sample_rainbow(phase)
            draw.text((x, y), ch, fill=color, font=font)
            non_empty += 1
            color_buckets[classify_neon_bucket(*color)] += 1

    # Very light phosphor bloom so dense 156x100 facial characters stay ultra-crisp!
    bloom = glyph_layer.filter(ImageFilter.GaussianBlur(radius=1.1))
    bloom = ImageEnhance.Brightness(bloom).enhance(0.28)
    composed = ImageChops.add(glyph_layer, bloom).convert("RGBA")

    # Fine subtle CRT scanlines (every 3px)
    crt = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    cdraw = ImageDraw.Draw(crt)
    for y in range(0, canvas_h, 3):
        cdraw.line([(0, y), (canvas_w, y)], fill=(6, 9, 18, 34), width=1)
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
        "engine": "lamiakajal-rainbow-ink-ascii-v4-hd-face",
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

    # High-resolution ASCII matrices for ultra-clear facial recognizability:
    showcase_lines = generate_ascii_matrix(cropped, cols=156, rows=100)
    hero_lines = generate_ascii_matrix(cropped, cols=148, rows=96)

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
