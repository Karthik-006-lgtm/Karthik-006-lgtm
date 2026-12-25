"""
Generate the complete Lamiakajal-grade animated Pixel-Neon SVG suite for Karthik-006-lgtm:
- hero-banner.svg        (1000x773: animated rainbow-ASCII portrait left + neofetch right + ASCII name + typewriter)
- portrait-ascii.svg     (1000x540: full-width centered animated rainbow-ASCII portrait showcase)
- heading-*.svg          (10 animated starfield + shooting-star + typewriter section headings)
- about-card.svg         (1000x240: animated cyberpunk About Me terminal card)
- skill-*.svg            (16 animated glowing neon skill cards)
- connect-*.svg          (6 animated glowing neon connect cards)
- service-*.svg          (4 animated "What I Do" capability cards)
- achievement-*.svg      (4 animated "Achievements & Milestones" cards)
- cta-card.svg           (1000x190: animated starfield + typewriter "Let's Work Together" card)
- footer-waves.svg       (1000x240: animated 3-layer flowing neon waves + stars + typewriter footer)

All SVGs are 100% self-contained, GitHub-camo-safe (pure SVG + SMIL/CSS animations, zero external images/JS).
"""

from __future__ import annotations

import json
import random
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI_DIR = ROOT / "assets" / "ui"
PORTRAIT_DIR = ROOT / "assets" / "portrait"
UI_DIR.mkdir(parents=True, exist_ok=True)

SHARED_DEFS = """
  <linearGradient id="rb" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1000" y2="0" spreadMethod="repeat">
    <stop offset="0" stop-color="#ff5f6d"/>
    <stop offset=".2" stop-color="#ffc371"/>
    <stop offset=".4" stop-color="#7ee787"/>
    <stop offset=".58" stop-color="#00f5ff"/>
    <stop offset=".78" stop-color="#58a6ff"/>
    <stop offset=".9" stop-color="#bc8cff"/>
    <stop offset="1" stop-color="#ff5f6d"/>
    <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1000 0" dur="7s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="bd" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#00f5ff"/>
    <stop offset=".45" stop-color="#58a6ff"/>
    <stop offset=".75" stop-color="#bc8cff"/>
    <stop offset="1" stop-color="#ff2e97"/>
  </linearGradient>
  <pattern id="crt" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" fill="#00f5ff" fill-opacity="0.035"/>
  </pattern>
  <filter id="fxg" x="-20%" y="-40%" width="140%" height="180%">
    <feGaussianBlur stdDeviation="3.2"/>
  </filter>
  <linearGradient id="fxshoot" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#ffffff" stop-opacity="0"/>
    <stop offset="1" stop-color="#ffffff" stop-opacity="0.95"/>
  </linearGradient>
"""

SHARED_STYLE = """
  svg { animation: fxin .7s ease-out both; }
  @keyframes fxin { from { opacity: 0; } to { opacity: 1; } }
  text { font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace; white-space: pre; }
  .fi { animation: fi 14s infinite both; }
  @keyframes fi { 0% { opacity: 0; } 5% { opacity: 1; } 90% { opacity: 1; } 96%, 100% { opacity: 0; } }
  .pulse { animation: fxbreath 3.8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
  @keyframes fxbreath { 0%, 100% { transform: scale(1); } 50% { transform: scale(.965); } }
"""


def starfield_group(w: int, h: int, seed: int, count: int = 12) -> str:
    rng = random.Random(seed)
    parts = [f'<g clip-path="url(#fxcard)">']
    for i in range(count):
        cx = rng.randint(24, w - 24)
        cy = rng.randint(10, h - 10)
        dur = round(rng.uniform(2.0, 4.4), 1)
        beg = round(rng.uniform(0.0, 3.8), 1)
        if i % 4 == 0:
            s = round(rng.uniform(3.2, 5.8), 1)
            m = round(s * 0.28, 2)
            parts.append(
                f'<g transform="translate({cx},{cy})"><path d="M0,-{s} L{m},-{m} L{s},0 L{m},{m} L0,{s} L-{m},{m} L-{s},0 L-{m},-{m} Z" fill="#ffffff" opacity=".2">'
                f'<animate attributeName="opacity" values=".12;.95;.12" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
                f'<animateTransform attributeName="transform" type="scale" values=".55;1.15;.55" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/>'
                f"</path></g>"
            )
        else:
            r = rng.choice([1.1, 1.5, 2.0])
            parts.append(
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" opacity=".2">'
                f'<animate attributeName="opacity" values=".1;.9;.1" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></circle>'
            )
    # Two subtle shooting stars
    for j in range(2):
        sx = rng.randint(120, w - 220)
        sy = rng.randint(8, max(16, h // 2))
        sdur = round(rng.uniform(9.0, 12.5), 1)
        sbeg = round(rng.uniform(1.0, 6.0), 1)
        parts.append(
            f'<g transform="translate({sx},{sy}) rotate(22)"><rect x="-46" y="-1" width="46" height="2" rx="1" fill="url(#fxshoot)" opacity="0">'
            f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;0.02;0.09;1" dur="{sdur}s" begin="{sbeg}s" repeatCount="indefinite"/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;170 0;170 0" keyTimes="0;0.09;1" dur="{sdur}s" begin="{sbeg}s" repeatCount="indefinite"/>'
            f"</rect></g>"
        )
    parts.append("</g>")
    return "\n".join(parts)


def ascii_lines_to_svg_texts(
    lines: list[str],
    start_x: float,
    start_y: float,
    font_size: float,
    line_step: float,
    char_w: float,
    grad_id: str,
) -> str:
    """Emit compact SVG <text> elements trimmed of leading/trailing spaces for crisp alignment."""
    out = []
    for i, raw in enumerate(lines):
        stripped = raw.rstrip()
        if not stripped:
            continue
        lead = len(stripped) - len(stripped.lstrip(" "))
        content = stripped[lead:]
        x = start_x + lead * char_w
        y = start_y + i * line_step
        text_len = len(content) * char_w
        safe = escape(content).replace(" ", "&#160;")
        out.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{font_size}" fill="url(#{grad_id})" '
            f'textLength="{text_len:.1f}" lengthAdjust="spacing">{safe}</text>'
        )
    return "\n".join(out)


def generate_hero_banner(hero_lines: list[str]) -> None:
    """Generate 1000x773 lamiakajal-style hero with live rainbow-ASCII portrait + neofetch + ASCII name + typewriter."""
    w, h = 1000, 773
    portrait_texts = ascii_lines_to_svg_texts(
        hero_lines, start_x=30.0, start_y=28.0, font_size=4.65, line_step=5.2, char_w=3.32, grad_id="g1"
    )

    name_ascii = [
        " _  __    _    ____ _____ _   _ ___ _  __ _______   __  _    _   _   __     __",
        "| |/ /   / \\  |  _ \\_   _| | | |_ _| |/ /| ____\\ \\ / / / \\  | \\ | |  \\ \\   / /",
        "| ' /   / _ \\ | |_) || | | |_| || || ' / |  _|  \\ V / / _ \\ |  \\| |   \\ \\ / / ",
        "| . \\  / ___ \\|  _ < | | |  _  || || . \\ | |___  | | / ___ \\| |\\  |    \\ V /  ",
        "|_|\\_\\/_/   \\_\\_| \\_\\|_| |_| |_|___|_|\\_\\|_____| |_|/_/   \\_\\_| \\_|     \\_/   ",
    ]
    name_texts = "\n".join(
        f'<text x="500" y="{586 + i * 20}" text-anchor="middle" font-size="14.5" font-weight="bold" fill="url(#rb)" xml:space="preserve">{escape(line).replace(" ", "&#160;")}</text>'
        for i, line in enumerate(name_ascii)
    )

    subtitle = "Full-Stack Developer  |  AI & Data Science"
    sub_w = len(subtitle) * 12.6
    sub_x = (w - sub_w) / 2.0

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Karthikeyan V — Full-Stack Developer | B.Tech AI and Data Science">
  <title>Karthikeyan V — Full-Stack Developer | B.Tech AI &amp; Data Science</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    {SHARED_DEFS}
    <linearGradient id="g1" gradientUnits="userSpaceOnUse" x1="34" y1="34" x2="520" y2="510" spreadMethod="repeat">
      <stop offset="0.000" stop-color="#ffffff"/>
      <stop offset="0.143" stop-color="#ff5f6d"/>
      <stop offset="0.286" stop-color="#ffc371"/>
      <stop offset="0.429" stop-color="#7ee787"/>
      <stop offset="0.571" stop-color="#00f5ff"/>
      <stop offset="0.714" stop-color="#58a6ff"/>
      <stop offset="0.857" stop-color="#bc8cff"/>
      <stop offset="1.000" stop-color="#ff7bb0"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="486 476" dur="9s" repeatCount="indefinite"/>
    </linearGradient>
    <clipPath id="tc">
      <rect x="{sub_x:.1f}" y="704" width="{sub_w:.1f}" height="34">
        <animate attributeName="width" values="0;{sub_w:.1f};{sub_w:.1f};0" keyTimes="0;0.42;0.90;1" dur="7s" repeatCount="indefinite"/>
      </rect>
    </clipPath>
  </defs>

  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="#0d1117" stroke="url(#bd)" stroke-width="1.6"/>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="url(#crt)"/>

  <!-- Left: Animated Rainbow-Gradient ASCII Portrait of Karthik -->
  {portrait_texts}

  <!-- Right: Animated Terminal Neofetch Block -->
  <text class="fi" fill="#00f5ff" x="556" y="110" font-size="17" font-weight="bold" style="animation-delay:0.2s">Karthik-006-lgtm@github ──────────</text>
  <g class="fi" style="animation-delay:0.35s">
    <text fill="#7ee787" x="556" y="144" font-size="16.5" font-weight="bold">Name:</text>
    <text fill="#e6edf3" x="676" y="144" font-size="16.5">Karthikeyan V</text>
  </g>
  <g class="fi" style="animation-delay:0.5s">
    <text fill="#58a6ff" x="556" y="176" font-size="16.5" font-weight="bold">Role:</text>
    <text fill="#e6edf3" x="676" y="176" font-size="16.5">Full-Stack Developer</text>
  </g>
  <g class="fi" style="animation-delay:0.65s">
    <text fill="#bc8cff" x="556" y="208" font-size="16.5" font-weight="bold">Degree:</text>
    <text fill="#e6edf3" x="676" y="208" font-size="16.5">B.Tech AI &amp; Data Science</text>
  </g>
  <g class="fi" style="animation-delay:0.8s">
    <text fill="#ff7bb0" x="556" y="240" font-size="16.5" font-weight="bold">Academic:</text>
    <text fill="#e6edf3" x="676" y="240" font-size="16.5">Class of 2027 (CGPA 8.26)</text>
  </g>
  <g class="fi" style="animation-delay:0.95s">
    <text fill="#ffc371" x="556" y="272" font-size="16.5" font-weight="bold">Core:</text>
    <text fill="#e6edf3" x="676" y="272" font-size="16.5">Java • Python • TypeScript</text>
  </g>
  <g class="fi" style="animation-delay:1.1s">
    <text fill="#00f5ff" x="556" y="304" font-size="16.5" font-weight="bold">Cloud:</text>
    <text fill="#e6edf3" x="676" y="304" font-size="16.5">AWS • Docker • CI/CD</text>
  </g>

  <text class="fi" fill="#bc8cff" x="556" y="352" font-size="17" font-weight="bold" style="animation-delay:1.25s">Contact ──────────────────────────</text>
  <g class="fi" style="animation-delay:1.4s">
    <text fill="#ffc371" x="556" y="384" font-size="16.5" font-weight="bold">Portfolio:</text>
    <text fill="#e6edf3" x="676" y="384" font-size="15.5">karthik-006-lgtm.github.io</text>
  </g>
  <g class="fi" style="animation-delay:1.55s">
    <text fill="#7ee787" x="556" y="416" font-size="16.5" font-weight="bold">Email:</text>
    <text fill="#e6edf3" x="676" y="416" font-size="16.5">kargmv009@gmail.com</text>
  </g>
  <g class="fi" style="animation-delay:1.7s">
    <text fill="#58a6ff" x="556" y="448" font-size="16.5" font-weight="bold">Honors:</text>
    <text fill="#e6edf3" x="676" y="448" font-size="16">1st Hackathon • 1 Paper</text>
  </g>

  <!-- Color swatches -->
  <rect x="556" y="476" width="32" height="14" rx="3" fill="#00f5ff"/>
  <rect x="596" y="476" width="32" height="14" rx="3" fill="#58a6ff"/>
  <rect x="636" y="476" width="32" height="14" rx="3" fill="#bc8cff"/>
  <rect x="676" y="476" width="32" height="14" rx="3" fill="#ff5f6d"/>
  <rect x="716" y="476" width="32" height="14" rx="3" fill="#ffc371"/>
  <rect x="756" y="476" width="32" height="14" rx="3" fill="#7ee787"/>

  <!-- Bottom Divider + ASCII Wordmark + Typewriter Subtitle -->
  <line x1="28" y1="548" x2="972" y2="548" stroke="url(#rb)" stroke-width="1.5" stroke-dasharray="4 6"/>
  {name_texts}

  <text x="{sub_x:.1f}" y="732" font-size="21" font-weight="bold" fill="url(#rb)" textLength="{sub_w:.1f}" lengthAdjust="spacing" clip-path="url(#tc)">{escape(subtitle).replace(" ", "&#160;")}</text>
  <rect x="{sub_x + sub_w + 4:.1f}" y="711" width="3.5" height="24" fill="#7ee787">
    <animate attributeName="opacity" values="1;0;1" dur="0.95s" repeatCount="indefinite"/>
  </rect>
</svg>
"""
    (UI_DIR / "hero-banner.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def generate_portrait_showcase(showcase_lines: list[str]) -> None:
    """Generate 1000x540 full-width centered animated rainbow-ASCII portrait showcase (like lamiakajal's picture-v6.svg)."""
    w, h = 1000, 540
    cols = len(showcase_lines[0]) if showcase_lines else 156
    char_w = 3.35
    start_x = (w - cols * char_w) / 2.0
    portrait_texts = ascii_lines_to_svg_texts(
        showcase_lines, start_x=start_x, start_y=24.0, font_size=4.65, line_step=5.0, char_w=char_w, grad_id="g2"
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Karthikeyan V — Animated Rainbow-Neon ASCII Portrait">
  <title>Karthikeyan V — Animated Rainbow-Neon ASCII Portrait</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    {SHARED_DEFS}
    <clipPath id="fxcard"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath>
    <linearGradient id="g2" gradientUnits="userSpaceOnUse" x1="250" y1="24" x2="750" y2="510" spreadMethod="repeat">
      <stop offset="0.000" stop-color="#ffffff"/>
      <stop offset="0.143" stop-color="#00f5ff"/>
      <stop offset="0.286" stop-color="#7ee787"/>
      <stop offset="0.429" stop-color="#ffc371"/>
      <stop offset="0.571" stop-color="#ff7bb0"/>
      <stop offset="0.714" stop-color="#bc8cff"/>
      <stop offset="0.857" stop-color="#58a6ff"/>
      <stop offset="1.000" stop-color="#ffffff"/>
      <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="500 486" dur="10s" repeatCount="indefinite"/>
    </linearGradient>
  </defs>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="#0d1117" stroke="url(#bd)" stroke-width="1.6"/>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="url(#crt)"/>
  {starfield_group(w, h, seed=42, count=14)}
  {portrait_texts}
</svg>
"""
    (UI_DIR / "portrait-ascii.svg").write_text(svg.strip() + "\n", encoding="utf-8")


HEADINGS = [
    ("heading-about", "About Me", 11),
    ("heading-skills", "Technical Skills", 22),
    ("heading-featured", "Featured Projects", 33),
    ("heading-social", "Find Me Online", 44),
    ("heading-stats", "GitHub Stats", 55),
    ("heading-time", "Spent My Time", 66),
    ("heading-snake", "Contribution Snake", 77),
    ("heading-what", "What I Do", 88),
    ("heading-achievements", "Achievements & Milestones", 99),
    ("heading-work", "Let's Work Together", 110),
]


def generate_section_headings() -> None:
    w, h = 1000, 72
    for slug, title, seed in HEADINGS:
        tw = len(title) * 14.4
        tx = (w - tw) / 2.0
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
  <title>{escape(title)}</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    {SHARED_DEFS}
    <clipPath id="fxcard"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath>
    <clipPath id="hc">
      <rect x="{tx:.1f}" y="20" width="{tw:.1f}" height="34">
        <animate attributeName="width" values="0;{tw:.1f};{tw:.1f};0" keyTimes="0;0.30;0.90;1" dur="6.5s" repeatCount="indefinite"/>
      </rect>
    </clipPath>
  </defs>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="#0d1117" stroke="url(#bd)" stroke-width="1.5"/>
  {starfield_group(w, h, seed=seed, count=10)}
  <text x="{tx:.1f}" y="46" font-size="24" font-weight="bold" fill="url(#rb)" textLength="{tw:.1f}" lengthAdjust="spacing" clip-path="url(#hc)">{escape(title).replace(" ", "&#160;")}</text>
  <rect x="{tx + tw + 4:.1f}" y="25" width="3" height="24" fill="#7ee787">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
</svg>
"""
        (UI_DIR / f"{slug}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def generate_about_card() -> None:
    """Centered colorful prose About Me card matching lamiakajal's exact style (no numbered bullet points!)."""
    w, h = 1000, 316
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="About Karthikeyan V">
  <title>About Karthikeyan V</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    {SHARED_DEFS}
    <clipPath id="fxcard"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath>
  </defs>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="#0d1117" stroke="url(#bd)" stroke-width="1.5"/>
  {starfield_group(w, h, seed=202, count=14)}

  <text x="500" y="58" text-anchor="middle" font-size="19" font-weight="bold">
    <tspan fill="#e6edf3">Hi, I&#x27;m </tspan><tspan fill="#bc8cff">Karthikeyan V</tspan><tspan fill="#e6edf3"> - a </tspan><tspan fill="#ff2e97">Full-Stack Developer</tspan><tspan fill="#e6edf3">.</tspan>
  </text>

  <text x="500" y="98" text-anchor="middle" font-size="18" font-weight="bold" fill="#e6edf3">
    I build intelligent, scalable web applications,
  </text>

  <text x="500" y="138" text-anchor="middle" font-size="18" font-weight="bold">
    <tspan fill="#e6edf3">from clean </tspan><tspan fill="#7ee787">front-end</tspan><tspan fill="#e6edf3"> interfaces to secure </tspan><tspan fill="#7ee787">back-end</tspan><tspan fill="#e6edf3"> &amp; </tspan><tspan fill="#00f5ff">AI</tspan><tspan fill="#e6edf3"> APIs.</tspan>
  </text>

  <text x="500" y="178" text-anchor="middle" font-size="18" font-weight="bold">
    <tspan fill="#e6edf3">Daily stack: </tspan><tspan fill="#ff7b54">Java</tspan><tspan fill="#e6edf3">, </tspan><tspan fill="#7ee787">Spring Boot</tspan><tspan fill="#e6edf3">, </tspan><tspan fill="#58a6ff">Python</tspan><tspan fill="#e6edf3">, </tspan><tspan fill="#00f5ff">FastAPI</tspan><tspan fill="#e6edf3">,</tspan>
  </text>

  <text x="500" y="218" text-anchor="middle" font-size="18" font-weight="bold">
    <tspan fill="#bc8cff">React</tspan><tspan fill="#e6edf3">, </tspan><tspan fill="#58a6ff">TypeScript</tspan><tspan fill="#e6edf3"> &amp; </tspan><tspan fill="#ffc371">PostgreSQL</tspan><tspan fill="#e6edf3">, with </tspan><tspan fill="#ff7bb0">AWS &amp; Docker</tspan><tspan fill="#e6edf3"> for cloud.</tspan>
  </text>

  <text x="500" y="254" text-anchor="middle" font-size="17" font-weight="bold" fill="#e6edf3">
    B.Tech AI &amp; Data Science (2027) · Turning ideas into real products.
  </text>

  <text x="500" y="290" text-anchor="middle" font-size="18" font-weight="bold" fill="#7ee787">
    Let&#x27;s build something great together.
  </text>
</svg>
"""
    (UI_DIR / "about-card.svg").write_text(svg.strip() + "\n", encoding="utf-8")


SKILLS = [
    ("skill-java", "Java 17/24", "Backend Core", "#ff7b54", "JV"),
    ("skill-spring-boot", "Spring Boot", "REST & Security", "#4ade80", "SB"),
    ("skill-python", "Python", "APIs & AI/ML", "#38bdf8", "PY"),
    ("skill-fastapi", "FastAPI", "Async Services", "#00f5ff", "FA"),
    ("skill-typescript", "TypeScript", "Typed Frontend", "#3b82f6", "TS"),
    ("skill-react", "React 18/19", "Component UI", "#00f5ff", "RE"),
    ("skill-nodejs", "Node.js", "Express & APIs", "#34d399", "ND"),
    ("skill-tailwind", "Tailwind CSS", "Design Systems", "#22d3ee", "TW"),
    ("skill-postgresql", "PostgreSQL", "RDS & Alembic", "#60a5fa", "PG"),
    ("skill-mysql", "MySQL 8", "Relational JPA", "#38bdf8", "MY"),
    ("skill-mongodb", "MongoDB", "Mongoose Vault", "#4ade80", "MG"),
    ("skill-aws", "AWS Cloud", "EC2 • RDS • S3", "#fbbf24", "AW"),
    ("skill-docker", "Docker", "Multi-Stage", "#3b82f6", "DK"),
    ("skill-scikit-learn", "scikit-learn", "ML Prediction", "#a855f7", "ML"),
    ("skill-gemini-ai", "Gemini & MCP", "AI Tooling", "#ff2e97", "AI"),
    ("skill-git-actions", "GitHub Actions", "CI/CD Pipelines", "#c084fc", "CI"),
]


def generate_skill_cards() -> None:
    w, h = 242, 68
    for idx, (slug, title, subtitle, accent, glyph) in enumerate(SKILLS):
        delay = f"-{(idx * 0.23) % 3.6:.2f}s"
        glow_beg = f"{(idx * 0.27) % 3.2:.2f}s"
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)} — {escape(subtitle)}">
  <title>{escape(title)} — {escape(subtitle)}</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    <filter id="fxg" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>
  <g class="pulse" style="animation-delay:{delay}">
    <g transform="translate(5,5)">
      <rect x="1" y="1" width="230" height="56" rx="10" fill="none" stroke="{accent}" stroke-width="3" filter="url(#fxg)" opacity=".15">
        <animate attributeName="opacity" values=".12;.55;.12" dur="3.6s" begin="{glow_beg}" repeatCount="indefinite"/>
      </rect>
      <rect x="1" y="1" width="230" height="56" rx="10" fill="#161b22" stroke="{accent}" stroke-opacity=".62"/>
      <rect x="13" y="12" width="34" height="34" rx="7" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.8"/>
      <text x="30" y="34" text-anchor="middle" fill="{accent}" font-size="13" font-weight="800">{escape(glyph)}</text>
      <text x="58" y="27" fill="#e6edf3" font-size="14" font-weight="bold">{escape(title)}</text>
      <text x="58" y="44" fill="#8b9cc0" font-size="11">{escape(subtitle)}</text>
    </g>
  </g>
</svg>
"""
        (UI_DIR / f"{slug}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


CONNECTS = [
    ("connect-github", "GitHub", "@Karthik-006-lgtm", "#00f5ff", "GH"),
    ("connect-linkedin", "LinkedIn", "in/karthikeyan-v", "#3b82f6", "IN"),
    ("connect-email", "Email", "kargmv009@gmail.com", "#ff2e97", "@@"),
    ("connect-portfolio", "Portfolio 2026", "Live Showcase", "#a855f7", "WEB"),
    ("connect-instagram", "Instagram", "@006_white_ghost", "#f472b6", "IG"),
    ("connect-interactive", "Pixel-Neon Site", "Interactive View ->", "#22d3ee", "CRT"),
]


def generate_connect_cards() -> None:
    w, h = 316, 68
    for idx, (slug, title, handle, accent, glyph) in enumerate(CONNECTS):
        delay = f"-{(idx * 0.4) % 3.6:.2f}s"
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}: {escape(handle)}">
  <title>{escape(title)}: {escape(handle)}</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    <filter id="fxg" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="3"/></filter>
  </defs>
  <g class="pulse" style="animation-delay:{delay}">
    <g transform="translate(5,5)">
      <rect x="1" y="1" width="304" height="56" rx="10" fill="none" stroke="{accent}" stroke-width="3" filter="url(#fxg)" opacity=".15">
        <animate attributeName="opacity" values=".12;.5;.12" dur="3.8s" begin="{idx * 0.35:.2f}s" repeatCount="indefinite"/>
      </rect>
      <rect x="1" y="1" width="304" height="56" rx="10" fill="#161b22" stroke="{accent}" stroke-opacity=".62"/>
      <rect x="13" y="12" width="38" height="34" rx="7" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.8"/>
      <text x="32" y="34" text-anchor="middle" fill="{accent}" font-size="12.5" font-weight="800">{escape(glyph)}</text>
      <text x="64" y="27" fill="#e6edf3" font-size="14.5" font-weight="bold">{escape(title)}</text>
      <text x="64" y="44" fill="{accent}" font-size="11.5">{escape(handle)}</text>
      <text x="290" y="34" text-anchor="end" fill="{accent}" font-size="14" font-weight="bold">&gt;</text>
    </g>
  </g>
</svg>
"""
        (UI_DIR / f"{slug}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


SERVICES = [
    (
        "service-fullstack",
        "Full-Stack Engineering",
        "End-to-end web platforms built with React 18/19,",
        "TypeScript, Vite, Tailwind CSS & clean REST APIs.",
        "#00f5ff",
        "FS",
    ),
    (
        "service-ai-mcp",
        "AI / ML & MCP Systems",
        "Model Context Protocol (MCP) tool servers, Gemini AI",
        "workflows, scikit-learn models & OCR pipelines.",
        "#bc8cff",
        "AI",
    ),
    (
        "service-backend",
        "Backend & Databases",
        "Java Spring Boot 3.2/3.5, FastAPI, Spring Security,",
        "PostgreSQL, MySQL 8, MongoDB & Alembic migrations.",
        "#7ee787",
        "DB",
    ),
    (
        "service-cloud",
        "Cloud & DevOps Delivery",
        "Multi-stage Docker builds, AWS (EC2, RDS, S3, ECS),",
        "GitHub Actions CI/CD & automated pytest suites.",
        "#ff7bb0",
        "CL",
    ),
]


def generate_service_cards() -> None:
    w, h = 450, 152
    for idx, (slug, title, line1, line2, accent, glyph) in enumerate(SERVICES):
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
  <title>{escape(title)}</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    <filter id="fxg" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="3.2"/></filter>
  </defs>
  <g class="pulse" style="animation-delay:-{idx * 0.6:.1f}s">
    <g transform="translate(5,5)">
      <rect x="1" y="1" width="438" height="140" rx="14" fill="none" stroke="{accent}" stroke-width="3" filter="url(#fxg)" opacity=".16">
        <animate attributeName="opacity" values=".12;.5;.12" dur="4s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite"/>
      </rect>
      <rect x="1" y="1" width="438" height="140" rx="14" fill="#161b22" stroke="{accent}" stroke-opacity=".62"/>
      <rect x="22" y="20" width="40" height="36" rx="8" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.8"/>
      <text x="42" y="43" text-anchor="middle" fill="{accent}" font-size="14" font-weight="800">{glyph}</text>
      <text x="76" y="44" fill="{accent}" font-size="17.5" font-weight="bold">{escape(title)}</text>
      <text x="22" y="88" fill="#c9d1d9" font-size="13">{escape(line1)}</text>
      <text x="22" y="109" fill="#c9d1d9" font-size="13">{escape(line2)}</text>
    </g>
  </g>
</svg>
"""
        (UI_DIR / f"{slug}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


ACHIEVEMENTS = [
    (
        "achievement-hackathon",
        "1st Place Hackathon Winner",
        "VERIFIED RECOGNITION",
        "Built and pitched an AI-powered full-stack",
        "solution under live hackathon constraints.",
        "#ffc371",
    ),
    (
        "achievement-research",
        "Research Publication",
        "ACADEMIC CONTRIBUTION",
        "Authored and published original research",
        "in Artificial Intelligence & Data Science.",
        "#bc8cff",
    ),
    (
        "achievement-academic",
        "B.Tech AI & Data Science",
        "CLASS OF 2027 • CGPA 8.26",
        "Strong academic foundation across ML,",
        "algorithms, databases & software engineering.",
        "#00f5ff",
    ),
    (
        "achievement-capstone",
        "Wipro CPP Enterprise Capstone",
        "CAREERNOVA AI • 92/92 TESTS",
        "Production FastAPI + React + AWS EC2/RDS",
        "platform with automated CI/CD quality gates.",
        "#7ee787",
    ),
]


def generate_achievement_cards() -> None:
    w, h = 450, 152
    for idx, (slug, title, badge, line1, line2, accent) in enumerate(ACHIEVEMENTS):
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">
  <title>{escape(title)}</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    <filter id="fxg" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="3.2"/></filter>
  </defs>
  <g class="pulse" style="animation-delay:-{idx * 0.55:.1f}s">
    <g transform="translate(5,5)">
      <rect x="1" y="1" width="438" height="140" rx="14" fill="none" stroke="{accent}" stroke-width="3" filter="url(#fxg)" opacity=".16">
        <animate attributeName="opacity" values=".12;.5;.12" dur="4s" begin="{idx * 0.45:.1f}s" repeatCount="indefinite"/>
      </rect>
      <rect x="1" y="1" width="438" height="140" rx="14" fill="#161b22" stroke="{accent}" stroke-opacity=".62"/>
      <text x="24" y="30" fill="{accent}" font-size="11" font-weight="bold" letter-spacing="1.2">{escape(badge)}</text>
      <text x="24" y="58" fill="#e6edf3" font-size="18" font-weight="bold">{escape(title)}</text>
      <text x="24" y="92" fill="#c9d1d9" font-size="13">{escape(line1)}</text>
      <text x="24" y="113" fill="#c9d1d9" font-size="13">{escape(line2)}</text>
    </g>
  </g>
</svg>
"""
        (UI_DIR / f"{slug}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def generate_cta_card() -> None:
    w, h = 1000, 190
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Let's work together">
  <title>Let's work together</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    {SHARED_DEFS}
    <clipPath id="fxcard"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath>
  </defs>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="#0d1117" stroke="url(#bd)" stroke-width="1.5"/>
  {starfield_group(w, h, seed=303, count=12)}
  <text x="500" y="64" text-anchor="middle" fill="url(#rb)" font-size="26" font-weight="bold">Have a project or role in mind?</text>
  <text x="500" y="106" text-anchor="middle" fill="#c9d1d9" font-size="16.5" font-weight="bold">I'm open to Full-Stack, Backend &amp; AI Engineering internships and collaborations.</text>
  <text x="500" y="142" text-anchor="middle" fill="#7ee787" font-size="16.5" font-weight="bold">Send me a message and let's build something reliable together.</text>
</svg>
"""
    (UI_DIR / "cta-card.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def generate_footer_waves() -> None:
    """Generate 1000x240 animated 3-layer flowing neon waves + stars + typewriter footer (like lamiakajal's footer-waves-v6.svg)."""
    w, h = 1000, 240
    title = "Thanks for visiting my profile!"
    tw = len(title) * 14.4
    tx = (w - tw) / 2.0

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Thanks for visiting my profile!">
  <title>Thanks for visiting my profile!</title>
  <style>{SHARED_STYLE}</style>
  <defs>
    {SHARED_DEFS}
    <clipPath id="fxcard"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12"/></clipPath>
    <clipPath id="hc">
      <rect x="{tx:.1f}" y="52" width="{tw:.1f}" height="34">
        <animate attributeName="width" values="0;{tw:.1f};{tw:.1f};0" keyTimes="0;0.42;0.90;1" dur="7s" repeatCount="indefinite"/>
      </rect>
    </clipPath>
    <linearGradient id="w1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#58a6ff"/><stop offset=".5" stop-color="#bc8cff"/><stop offset="1" stop-color="#ff7bb0"/></linearGradient>
    <linearGradient id="w2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#00f5ff"/><stop offset=".5" stop-color="#7ee787"/><stop offset="1" stop-color="#ffc371"/></linearGradient>
    <linearGradient id="w3" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff7bb0"/><stop offset=".5" stop-color="#ffc371"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
  </defs>
  <rect x=".8" y=".8" width="{w-1.6}" height="{h-1.6}" rx="12" fill="#0d1117" stroke="url(#bd)" stroke-width="1.5"/>
  {starfield_group(w, h, seed=404, count=14)}

  <g clip-path="url(#fxcard)">
    <path d="M0 168 Q 125 146 250 168 T 500 168 T 750 168 T 1000 168 T 1250 168 T 1500 168 V 240 H 0 Z" fill="url(#w3)" fill-opacity="0.28">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-500 0" dur="9s" repeatCount="indefinite"/>
    </path>
    <path d="M0 180 Q 105 154 210 180 T 420 180 T 630 180 T 840 180 T 1050 180 T 1260 180 T 1470 180 V 240 H 0 Z" fill="url(#w2)" fill-opacity="0.40">
      <animateTransform attributeName="transform" type="translate" from="-420 0" to="0 0" dur="7s" repeatCount="indefinite"/>
    </path>
    <path d="M0 192 Q 140 162 280 192 T 560 192 T 840 192 T 1120 192 T 1400 192 T 1680 192 V 240 H 0 Z" fill="url(#w1)" fill-opacity="0.54">
      <animateTransform attributeName="transform" type="translate" from="0 0" to="-560 0" dur="11s" repeatCount="indefinite"/>
    </path>
  </g>

  <text x="{tx:.1f}" y="76" font-size="24" font-weight="bold" fill="url(#rb)" textLength="{tw:.1f}" lengthAdjust="spacing" clip-path="url(#hc)">{escape(title).replace(" ", "&#160;")}</text>
  <rect x="{tx + tw + 4:.1f}" y="55" width="3" height="24" fill="#7ee787">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
  <text x="500" y="114" text-anchor="middle" fill="#c9d1d9" font-size="15.5">Always learning, always building.  •  KARTHIKEYAN V</text>
</svg>
"""
    (UI_DIR / "footer-waves.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def main() -> None:
    ascii_path = PORTRAIT_DIR / "karthik-ascii-lines.json"
    if not ascii_path.exists():
        raise FileNotFoundError(f"Run scripts/process_portrait.py first to generate {ascii_path}")
    ascii_data = json.loads(ascii_path.read_text(encoding="utf-8"))

    # Remove old footer-banner.svg if replaced by footer-waves.svg
    old_footer = UI_DIR / "footer-banner.svg"
    if old_footer.exists():
        old_footer.unlink()

    generate_hero_banner(ascii_data["hero"])
    generate_portrait_showcase(ascii_data["showcase"])
    generate_section_headings()
    generate_about_card()
    generate_skill_cards()
    generate_connect_cards()
    generate_service_cards()
    generate_achievement_cards()
    generate_cta_card()
    generate_footer_waves()
    print(f"Generated complete animated UI SVG suite in {UI_DIR}: {len(list(UI_DIR.glob('*.svg')))} SVG files")


if __name__ == "__main__":
    main()
