"""
True Multi-Colour Pixel-ASCII Terminal Portrait Engine for Karthik-006-lgtm.

Transforms Karthik's authentic photograph (assets/portrait/karthik-source.jpg) into:
1. assets/portrait/karthik-original.jpg   — Crisp 800x800 HD original portrait fallback
2. assets/portrait/karthik-pixel-crt.png  — High-res 960x960 multi-colour ASCII /
                                            character-density cyberpunk terminal portrait
3. assets/portrait/portrait-meta.json     — Automated QA telemetry (dimensions,
                                            multi-colour distribution, pixel divergence)

Never overwrites or deletes the original source photograph.
"""

from __future__ import annotations

from collections import deque
import json
import math
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PORTRAIT_DIR = ROOT / "assets" / "portrait"
PORTRAIT_DIR.mkdir(parents=True, exist_ok=True)

# Detailed ASCII character-density ramp (sparse -> dense)
ASCII_RAMP = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

# Coordinated multi-colour cyberpunk neon palette (RGB)
COL_BG = (5, 8, 18)
COL_CYAN = (0, 245, 255)       # Electric Cyan — bright facial details & highlights
COL_BLUE = (59, 130, 246)      # Neon Blue — shadows & depth
COL_VIOLET = (168, 85, 247)    # Electric Violet — hair, contours & transitions
COL_MAGENTA = (255, 46, 151)   # Magenta / Hot Pink — selective highlights & contrast
COL_EMERALD = (16, 224, 152)   # Emerald Green — limited accent band
COL_AMBER = (255, 191, 64)     # Warm Amber — subtle skin-tone highlights


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * max(0.0, min(1.0, t))


def lerp_rgb(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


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
    """Frame Karthik's head, glasses, moustache, and shoulders cleanly in a 1:1 square."""
    w, h = img.size
    side = int(min(w, h) * 0.72)
    cx = int(w * 0.43)
    cy = int(h * 0.46)
    left = max(0, min(w - side, cx - side // 2))
    top = max(0, min(h - side, cy - side // 2))
    cropped = img.crop((left, top, left + side, top + side))
    return cropped.resize((out_size, out_size), Image.Resampling.LANCZOS)


def build_foreground_mask(rgb_grid: Image.Image) -> list[list[float]]:
    """
    Border-connected flood-fill to separate the outdoor sky/ocean/bright wall background
    from Karthik's actual hair, face, glasses, and shirt silhouette (zero artificial oval halo).
    Returns a 2D float mask [row][col] where 1.0 = subject, 0.0 = background.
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
        # Cool sky / ocean tones (blue >= red - 6 and bright enough)
        cool_sky = (b >= r - 6) and (g >= r - 10) and (lum > 76)
        # Bright sunlit concrete/railing behind shoulders
        bright_wall = (lum > 182) and (abs(r - b) < 28)
        # Light pole in top sky
        top_pole = (ny < 0.19) and (lum > 68)
        return cool_sky or bright_wall or top_pole

    # Seed from top, left, and right edges (above lower torso)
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

    # Smooth 1-cell feather at the silhouette boundary
    mask = [[0.0 if is_bg[y][x] else 1.0 for x in range(cols)] for y in range(rows)]
    feathered = [[mask[y][x] for x in range(cols)] for y in range(rows)]
    for y in range(1, rows - 1):
        for x in range(1, cols - 1):
            if mask[y][x] == 0.0:
                neighbors = mask[y - 1][x] + mask[y + 1][x] + mask[y][x - 1] + mask[y][x + 1]
                if neighbors > 0:
                    feathered[y][x] = 0.28
    return feathered


def map_neon_colour(
    norm_lum: float,
    raw_lum: float,
    edge: float,
    nx: float,
    ny: float,
    r: int,
    g: int,
    b: int,
) -> tuple[int, int, int]:
    """
    Multi-colour cyberpunk neon mapping across brightness, spatial position,
    edge contours, and skin warmth.
    Uses Electric Cyan, Neon Blue, Electric Violet, Magenta, Emerald Green (limited), and Warm Amber.
    """
    is_skin = (r > g + 14) and (g > b + 10) and (r > 75) and (ny < 0.74)
    is_shirt = (ny >= 0.65) and (r > b + 8) and (raw_lum > 0.24)
    is_hair_or_frame = (raw_lum < 0.24)

    # Smooth diagonal + radial phase for rich multi-colour cyberpunk flow
    wave = 0.5 + 0.5 * math.sin((nx * 2.4 + ny * 1.4 - 0.6) * math.pi)

    if is_hair_or_frame:
        # Hair, glasses frame, eyebrows, moustache: Electric Violet & Neon Blue + crisp Magenta/Cyan edge rim
        base = lerp_rgb(COL_BLUE, COL_VIOLET, 0.55 + 0.45 * nx)
        if edge > 0.22:
            rim = COL_CYAN if nx < 0.46 else COL_MAGENTA
            base = lerp_rgb(base, rim, min(0.85, edge * 1.25))
        intensity = lerp(0.55, 0.98, max(norm_lum * 0.7, edge))
    elif is_skin:
        # Face & skin: Electric Cyan highlights + subtle Warm Amber on cheeks/nose + Magenta contour on right
        if norm_lum > 0.62:
            base = lerp_rgb(COL_CYAN, COL_AMBER, 0.46)
            if nx > 0.50:
                base = lerp_rgb(base, COL_MAGENTA, 0.35)
        elif norm_lum > 0.36:
            base = lerp_rgb(COL_AMBER, COL_MAGENTA, max(0.0, (nx - 0.36) * 1.6))
            if nx < 0.38:
                base = lerp_rgb(base, COL_CYAN, 0.52)
        else:
            base = lerp_rgb(COL_VIOLET, COL_BLUE, 0.45)
        intensity = lerp(0.68, 1.0, norm_lum)
    elif is_shirt:
        # Shirt & collar: Cyan / Electric Blue / Magenta folds + controlled Emerald Green accent on lower-left
        if nx < 0.36 and ny > 0.74:
            base = lerp_rgb(COL_EMERALD, COL_CYAN, 0.35)
        elif nx > 0.58:
            base = lerp_rgb(COL_VIOLET, COL_MAGENTA, 0.45 + 0.45 * norm_lum)
        else:
            base = lerp_rgb(COL_BLUE, COL_CYAN, norm_lum * 0.85 + 0.15 * wave)
        intensity = lerp(0.55, 0.96, norm_lum)
    else:
        # Transitions & contours
        if norm_lum > 0.65:
            base = lerp_rgb(COL_CYAN, COL_MAGENTA, nx)
        else:
            base = lerp_rgb(COL_BLUE, COL_VIOLET, wave)
        intensity = lerp(0.58, 0.95, norm_lum)

    return (
        int(min(255, base[0] * intensity)),
        int(min(255, base[1] * intensity)),
        int(min(255, base[2] * intensity)),
    )


def classify_neon_bucket(r: int, g: int, b: int) -> str:
    """Classify a rendered neon RGB colour into one of the 6 palette families."""
    if r >= 165 and g >= 115 and b <= 135:
        return "amber"
    if r >= 150 and b >= 100 and g <= 115:
        return "magenta"
    if g >= 145 and b >= 145 and r <= 120:
        return "cyan"
    if g >= 130 and g > b + 12 and r <= 105:
        return "emerald"
    if r >= 85 and b >= 135 and g <= 130:
        return "violet"
    return "blue"


def render_ascii_pixel_portrait(cropped: Image.Image) -> tuple[Image.Image, dict]:
    """
    Generate a 960x960 multi-colour ASCII / character-density cyberpunk terminal portrait.
    Grid: 120 columns x 96 rows (8x10 px per crisp monospace glyph cell).
    """
    cols, rows = 120, 96
    cell_w, cell_h = 8, 10
    canvas_w, canvas_h = cols * cell_w, rows * cell_h  # 960 x 960

    enhanced = ImageEnhance.Contrast(cropped).enhance(1.18)
    enhanced = ImageEnhance.Sharpness(enhanced).enhance(1.4)

    rgb_grid = enhanced.resize((cols, rows), Image.Resampling.BILINEAR).convert("RGB")
    gray_hi = enhanced.convert("L")
    edges_hi = gray_hi.filter(ImageFilter.FIND_EDGES)
    edges_hi = ImageEnhance.Contrast(edges_hi).enhance(1.8)

    gray_grid = gray_hi.resize((cols, rows), Image.Resampling.BILINEAR)
    edge_grid = edges_hi.resize((cols, rows), Image.Resampling.BILINEAR)

    fg_mask = build_foreground_mask(rgb_grid)

    rgb_px = rgb_grid.load()
    gray_px = gray_grid.load()
    edge_px = edge_grid.load()

    # Compute percentile luminance bounds on SUBJECT pixels ONLY for optimal facial contrast
    subj_lums = sorted(
        gray_px[x, y] / 255.0
        for y in range(rows)
        for x in range(cols)
        if fg_mask[y][x] >= 0.9
    )
    lo = subj_lums[int(len(subj_lums) * 0.03)] if subj_lums else 0.05
    hi = subj_lums[int(len(subj_lums) * 0.97)] if subj_lums else 0.95
    span = max(0.2, hi - lo)

    glyph_layer = Image.new("RGB", (canvas_w, canvas_h), COL_BG)
    draw = ImageDraw.Draw(glyph_layer)
    font = load_mono_font(size=10)

    ramp_len = len(ASCII_RAMP)
    color_buckets = {"cyan": 0, "blue": 0, "violet": 0, "magenta": 0, "emerald": 0, "amber": 0}
    non_empty_chars = 0

    for row in range(rows):
        ny = row / float(rows - 1)
        y = row * cell_h
        for col in range(cols):
            nx = col / float(cols - 1)
            x = col * cell_w
            fg = fg_mask[row][col]

            if fg < 0.2:
                # Subtle sparse cyberpunk terminal dust in deep dark background
                if (row * 17 + col * 31) % 37 == 0:
                    draw.text((x, y - 1), ".", fill=(22, 42, 78), font=font)
                continue

            r, g, b = rgb_px[col, row]
            raw_lum = gray_px[col, row] / 255.0
            norm_lum = max(0.0, min(1.0, (raw_lum - lo) / span))
            # Boost facial luminance & contrast so eyes, glasses, nose & moustache pop clearly,
            # while slightly softening the bright shirt so the face is the unmistakable centerpiece.
            edge = edge_px[col, row] / 255.0
            in_face = (0.22 < nx < 0.68) and (0.28 < ny < 0.74)
            if in_face:
                gamma_lum = min(1.0, (norm_lum ** 0.72) * 1.18 + 0.06)
            elif ny > 0.72:
                gamma_lum = (norm_lum ** 0.95) * 0.80
            else:
                gamma_lum = norm_lum ** 0.86

            # Preserve crisp hair/glasses/moustache structure while keeping facial highlights bright
            if raw_lum < 0.20:
                density = (0.22 + 0.48 * edge + (0.20 - raw_lum) * 0.65) * fg
            else:
                density = (0.16 + 0.78 * gamma_lum + 0.18 * edge) * fg

            density = max(0.0, min(1.0, density))
            idx = max(1, int(density * (ramp_len - 1)))
            ch = ASCII_RAMP[idx]

            color = map_neon_colour(gamma_lum, raw_lum, edge, nx, ny, r, g, b)
            if fg < 0.9:
                color = tuple(int(c * 0.45) for c in color)

            draw.text((x, y - 1), ch, fill=color, font=font)
            non_empty_chars += 1
            color_buckets[classify_neon_bucket(*color)] += 1

    # 1. Restrained RGB chromatic aberration (+1px red, -1px blue at 24% blend)
    r_ch, g_ch, b_ch = glyph_layer.split()
    r_shift = ImageChops.offset(r_ch, 1, 0)
    b_shift = ImageChops.offset(b_ch, -1, 0)
    chroma = Image.merge("RGB", (r_shift, g_ch, b_shift))
    sharp_base = Image.blend(glyph_layer, chroma, 0.24)

    # 2. Controlled phosphor glow (subtle additive bloom behind sharp characters)
    bloom = sharp_base.filter(ImageFilter.GaussianBlur(radius=1.7))
    bloom = ImageEnhance.Brightness(bloom).enhance(0.40)
    composed = ImageChops.add(sharp_base, bloom).convert("RGBA")

    # 3. Crisp CRT scanlines (every 3px) + subtle pixel-grid texture
    crt = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    cdraw = ImageDraw.Draw(crt)
    for y in range(0, canvas_h, 3):
        cdraw.line([(0, y), (canvas_w, y)], fill=(3, 5, 12, 58), width=1)
    for x in range(0, canvas_w, cell_w):
        cdraw.line([(x, 0), (x, canvas_h)], fill=(0, 245, 255, 8), width=1)
    composed = Image.alpha_composite(composed, crt)

    # 4. Sleek cyberpunk terminal bezel & pixel corner brackets
    bdraw = ImageDraw.Draw(composed)
    bdraw.rectangle([0, 0, canvas_w - 1, canvas_h - 1], outline=(7, 10, 20, 255), width=8)
    bdraw.rectangle([8, 8, canvas_w - 9, canvas_h - 9], outline=(0, 245, 255, 185), width=2)
    br, th = 36, 5
    bdraw.rectangle([6, 6, 6 + br, 6 + th], fill=(0, 245, 255, 255))
    bdraw.rectangle([6, 6, 6 + th, 6 + br], fill=(0, 245, 255, 255))
    bdraw.rectangle([canvas_w - 7 - br, 6, canvas_w - 7, 6 + th], fill=(255, 46, 151, 255))
    bdraw.rectangle([canvas_w - 7 - th, 6, canvas_w - 7, 6 + br], fill=(255, 46, 151, 255))
    bdraw.rectangle([6, canvas_h - 7 - th, 6 + br, canvas_h - 7], fill=(168, 85, 247, 255))
    bdraw.rectangle([6, canvas_h - 7 - br, 6 + th, canvas_h - 7], fill=(168, 85, 247, 255))
    bdraw.rectangle([canvas_w - 7 - br, canvas_h - 7 - th, canvas_w - 7, canvas_h - 7], fill=(0, 245, 255, 255))
    bdraw.rectangle([canvas_w - 7 - th, canvas_h - 7 - br, canvas_w - 7, canvas_h - 7], fill=(0, 245, 255, 255))

    final_img = composed.convert("RGB")
    total_colored = max(1, non_empty_chars)
    color_pcts = {k: round((v / total_colored) * 100.0, 2) for k, v in color_buckets.items()}
    meta = {
        "engine": "multi-colour-pixel-ascii-v2",
        "grid_cols": cols,
        "grid_rows": rows,
        "output_size": [canvas_w, canvas_h],
        "non_empty_glyphs": non_empty_chars,
        "color_distribution_pct": color_pcts,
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

    ascii_portrait, meta = render_ascii_pixel_portrait(cropped)
    pixel_out = PORTRAIT_DIR / "karthik-pixel-crt.png"
    ascii_portrait.save(pixel_out, format="PNG", optimize=True)

    # Measure mean absolute RGB difference against resized original
    orig_cmp = cropped.resize(ascii_portrait.size, Image.Resampling.BILINEAR)
    diff = ImageChops.difference(ascii_portrait, orig_cmp)
    hist = diff.histogram()
    total_pixels = ascii_portrait.size[0] * ascii_portrait.size[1] * 3
    mean_diff = sum((i % 256) * count for i, count in enumerate(hist)) / float(total_pixels)
    meta["mean_rgb_diff_vs_original"] = round(mean_diff, 2)
    meta["original_size"] = list(cropped.size)

    meta_out = PORTRAIT_DIR / "portrait-meta.json"
    meta_out.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

    print(f"Saved HD original: {original_out} ({original_out.stat().st_size} bytes)")
    print(f"Saved Multi-Colour Pixel-ASCII portrait: {pixel_out} ({pixel_out.stat().st_size} bytes)")
    print(f"Mean RGB diff vs original: {meta['mean_rgb_diff_vs_original']}")
    print(f"Neon colour distribution (%): {meta['color_distribution_pct']}")


if __name__ == "__main__":
    main()
