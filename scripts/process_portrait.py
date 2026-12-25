"""
Process Karthik's authentic photograph into:
1. assets/portrait/karthik-original.jpg   — Crisp, properly framed HD square portrait fallback
2. assets/portrait/karthik-pixel-crt.png  — Razor-sharp Pixel-CRT cyberpunk portrait (no blurry upscaling)

Preserves Karthik's real likeness and identity.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PORTRAIT_DIR = ROOT / "assets" / "portrait"
PORTRAIT_DIR.mkdir(parents=True, exist_ok=True)

DEFAULT_SOURCE = Path(
    r"C:\Users\karthik\.gemini\antigravity\brain\6bf7363a-82c7-4073-8b43-0841017c3a41\scratch\audit_data\karthik_photo_raw.jpg"
)


def crop_head_and_shoulders(img: Image.Image) -> Image.Image:
    """Frame Karthik's face and upper shoulders cleanly in a 1:1 square crop."""
    w, h = img.size
    # In the original vertical photo, Karthik's face is slightly left of center (~41% X, ~43% Y).
    side = int(min(w, h) * 0.72)
    cx = int(w * 0.43)
    cy = int(h * 0.46)
    left = max(0, min(w - side, cx - side // 2))
    top = max(0, min(h - side, cy - side // 2))
    cropped = img.crop((left, top, left + side, top + side))
    return cropped.resize((560, 560), Image.Resampling.LANCZOS)


def make_pixel_crt_portrait(cropped: Image.Image) -> Image.Image:
    """Create a crisp Pixel-CRT cyberpunk portrait while preserving exact facial likeness."""
    size = 560
    # 1. Crisp 4px pixel grid (140x140 -> 560x560 via NEAREST)
    pixel_w = 140
    small = cropped.resize((pixel_w, pixel_w), Image.Resampling.BILINEAR)
    # Gentle contrast + color richness before pixelating so features stay super legible
    small = ImageEnhance.Contrast(small).enhance(1.12)
    small = ImageEnhance.Color(small).enhance(1.06)
    small = ImageEnhance.Sharpness(small).enhance(1.25)
    pixelated = small.resize((size, size), Image.Resampling.NEAREST).convert("RGBA")

    # 2. Smooth cyberpunk gradient tint & subtle dark corner vignette (keeps center face natural!)
    overlay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = overlay.load()
    half = size / 2.0
    for y in range(size):
        dy = (y - half) / half
        for x in range(size):
            dx = (x - half) / half
            dist = (dx * dx + dy * dy) ** 0.5
            # Smooth left-to-right cyan (0,245,255) -> purple/magenta (188,56,255) blend
            t = max(0.0, min(1.0, (dx + 1.0) * 0.5))
            r = int(0 * (1.0 - t) + 188 * t)
            g = int(245 * (1.0 - t) + 56 * t)
            b = int(255 * (1.0 - t) + 255 * t)
            if dist > 0.58:
                strength = min(1.0, (dist - 0.58) / 0.72)
                alpha = int(strength * 64)
                px[x, y] = (r, g, b, alpha)

    composed = Image.alpha_composite(pixelated, overlay)

    # 3. Crisp CRT horizontal scanlines (every 4px, subtle 1px dark line)
    scan = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(scan)
    for y in range(0, size, 4):
        draw.line([(0, y), (size, y)], fill=(6, 9, 19, 40), width=1)
    composed = Image.alpha_composite(composed, scan)

    # 4. Cyberpunk pixel-neon frame border & stepped pixel corners
    frame = ImageDraw.Draw(composed)
    frame.rectangle([0, 0, size - 1, size - 1], outline=(7, 10, 20, 255), width=6)
    frame.rectangle([6, 6, size - 7, size - 7], outline=(0, 245, 255, 210), width=2)
    bracket = 28
    th = 4
    # Top-left (cyan)
    frame.rectangle([4, 4, 4 + bracket, 4 + th], fill=(0, 245, 255, 255))
    frame.rectangle([4, 4, 4 + th, 4 + bracket], fill=(0, 245, 255, 255))
    # Top-right (magenta)
    frame.rectangle([size - 5 - bracket, 4, size - 5, 4 + th], fill=(255, 46, 151, 255))
    frame.rectangle([size - 5 - th, 4, size - 5, 4 + bracket], fill=(255, 46, 151, 255))
    # Bottom-left (purple)
    frame.rectangle([4, size - 5 - th, 4 + bracket, size - 5], fill=(168, 85, 247, 255))
    frame.rectangle([4, size - 5 - bracket, 4 + th, size - 5], fill=(168, 85, 247, 255))
    # Bottom-right (cyan)
    frame.rectangle([size - 5 - bracket, size - 5 - th, size - 5, size - 5], fill=(0, 245, 255, 255))
    frame.rectangle([size - 5 - th, size - 5 - bracket, size - 5, size - 5], fill=(0, 245, 255, 255))

    return composed.convert("RGB")


def main() -> None:
    src_path = PORTRAIT_DIR / "karthik-source.jpg"
    if not src_path.exists():
        if DEFAULT_SOURCE.exists():
            src_path.write_bytes(DEFAULT_SOURCE.read_bytes())
        else:
            raise FileNotFoundError(f"Portrait source not found at {src_path} or {DEFAULT_SOURCE}")

    raw = ImageOps.exif_transpose(Image.open(src_path)).convert("RGB")
    print(f"Loaded source portrait: {raw.size}")

    cropped = crop_head_and_shoulders(raw)
    original_out = PORTRAIT_DIR / "karthik-original.jpg"
    cropped.save(original_out, format="JPEG", quality=92, optimize=True)
    print(f"Saved HD original portrait: {original_out} ({original_out.stat().st_size} bytes)")

    pixel_crt = make_pixel_crt_portrait(cropped)
    pixel_out = PORTRAIT_DIR / "karthik-pixel-crt.png"
    pixel_crt.save(pixel_out, format="PNG", optimize=True)
    print(f"Saved Pixel-CRT portrait: {pixel_out} ({pixel_out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
