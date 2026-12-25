"""
Generate Pixel-Neon Cyberpunk UI SVG assets for Karthik-006-lgtm's GitHub profile:
- assets/ui/hero-banner.svg        (1000x370)
- assets/ui/skill-*.svg            (16 verified tech skill cards, 242x68)
- assets/ui/connect-*.svg          (6 verified connect cards, 316x68)
- assets/ui/footer-banner.svg      (1000x110)

All SVGs are self-contained, GitHub-camo-safe (no external image links, no JS),
with subtle CRT scanlines, pixel-stepped corners, and neon cyan/blue/purple/magenta accents.
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI_DIR = ROOT / "assets" / "ui"
UI_DIR.mkdir(parents=True, exist_ok=True)

PALETTE = {
    "bg": "#070a14",
    "surface": "#0d1326",
    "surface_alt": "#111936",
    "cyan": "#00f5ff",
    "blue": "#3b82f6",
    "purple": "#a855f7",
    "magenta": "#ff2e97",
    "green": "#22d3ee",
    "text": "#e6edf3",
    "muted": "#8b9cc0",
}

SCANLINE_DEFS = """
<pattern id="crt" width="4" height="4" patternUnits="userSpaceOnUse">
  <rect width="4" height="1" fill="#00f5ff" fill-opacity="0.04"/>
</pattern>
<linearGradient id="neonBorder" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0%" stop-color="#00f5ff"/>
  <stop offset="35%" stop-color="#3b82f6"/>
  <stop offset="70%" stop-color="#a855f7"/>
  <stop offset="100%" stop-color="#ff2e97"/>
</linearGradient>
<linearGradient id="neonFlow" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1000" y2="0" spreadMethod="repeat">
  <stop offset="0%" stop-color="#00f5ff"/>
  <stop offset="28%" stop-color="#3b82f6"/>
  <stop offset="56%" stop-color="#a855f7"/>
  <stop offset="82%" stop-color="#ff2e97"/>
  <stop offset="100%" stop-color="#00f5ff"/>
  <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1000 0" dur="8s" repeatCount="indefinite"/>
</linearGradient>
<filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur stdDeviation="2.6" result="blur"/>
  <feMerge>
    <feMergeNode in="blur"/>
    <feMergeNode in="SourceGraphic"/>
  </feMerge>
</filter>
"""


def pixel_corners(w: int, h: int, pad: int = 8, size: int = 16) -> str:
    """Return crisp pixel-stepped corner brackets in cyan/magenta/purple."""
    return f"""
  <path d="M {pad} {pad+size} L {pad} {pad} L {pad+size} {pad}" fill="none" stroke="#00f5ff" stroke-width="2.5" stroke-linecap="square"/>
  <path d="M {w-pad-size} {pad} L {w-pad} {pad} L {w-pad} {pad+size}" fill="none" stroke="#ff2e97" stroke-width="2.5" stroke-linecap="square"/>
  <path d="M {pad} {h-pad-size} L {pad} {h-pad} L {pad+size} {h-pad}" fill="none" stroke="#a855f7" stroke-width="2.5" stroke-linecap="square"/>
  <path d="M {w-pad-size} {h-pad} L {w-pad} {h-pad} L {w-pad} {h-pad-size}" fill="none" stroke="#00f5ff" stroke-width="2.5" stroke-linecap="square"/>
"""


def generate_hero_banner() -> None:
    w, h = 1000, 370
    ascii_lines = [
        "██╗  ██╗ █████╗ ██████╗ ████████╗██╗  ██╗██╗██╗  ██╗",
        "██║ ██╔╝██╔══██╗██╔══██╗╚══██╔══╝██║  ██║██║██║ ██╔╝",
        "█████╔╝ ███████║██████╔╝   ██║   ███████║██║█████╔╝ ",
        "██╔═██╗ ██╔══██║██╔══██╗   ██║   ██╔══██║██║██╔═██╗ ",
        "██║  ██╗██║  ██║██║  ██║   ██║   ██║  ██║██║██║  ██╗",
        "╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝",
    ]
    ascii_svg = "\n".join(
        f'  <text x="42" y="{94 + i * 20}" fill="url(#neonFlow)" font-size="14.5" font-weight="700" xml:space="preserve">{escape(line)}</text>'
        for i, line in enumerate(ascii_lines)
    )

    subtitle = "Full-Stack Developer  //  B.Tech AI &amp; Data Science"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Karthikeyan V — Full-Stack Developer and B.Tech AI and Data Science">
  <title>Karthikeyan V — Full-Stack Developer | B.Tech AI &amp; Data Science</title>
  <defs>
    {SCANLINE_DEFS}
    <clipPath id="typeClip">
      <rect x="42" y="218" width="540" height="32">
        <animate attributeName="width" values="0;540;540;0" keyTimes="0;0.38;0.90;1" dur="9s" repeatCount="indefinite"/>
      </rect>
    </clipPath>
  </defs>
  <style>
    text {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace; }}
  </style>

  <!-- Outer cyberpunk frame -->
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="{PALETTE['bg']}" stroke="url(#neonBorder)" stroke-width="1.8"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="url(#crt)"/>

  <!-- Top window bar -->
  <rect x="2" y="2" width="{w-4}" height="38" rx="10" fill="#0b1124"/>
  <line x1="2" y1="40" x2="{w-2}" y2="40" stroke="#1e2d52" stroke-width="1"/>
  <rect x="18" y="15" width="10" height="10" fill="#ff2e97"/>
  <rect x="34" y="15" width="10" height="10" fill="#a855f7"/>
  <rect x="50" y="15" width="10" height="10" fill="#00f5ff"/>
  <text x="76" y="25" fill="#8b9cc0" font-size="12.5" font-weight="600">karthik@github: ~/Karthik-006-lgtm  [PIXEL-NEON OS v2.6]</text>
  <rect x="854" y="12" width="124" height="18" rx="4" fill="#00f5ff" fill-opacity="0.12" stroke="#00f5ff" stroke-opacity="0.5"/>
  <circle cx="868" cy="21" r="3.5" fill="#00f5ff">
    <animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/>
  </circle>
  <text x="879" y="25" fill="#00f5ff" font-size="11" font-weight="700">SYS: ONLINE</text>

  <!-- Pixel Grid Accents -->
  {pixel_corners(w, h, pad=12, size=14)}

  <!-- Left Column: ASCII Wordmark + Typing Subtitle + Stack Pills -->
  <text x="42" y="68" fill="#00f5ff" font-size="12" font-weight="700" letter-spacing="2">&gt; INITIALIZING DEVELOPER PROFILE // KARTHIKEYAN V</text>
  {ascii_svg}

  <g clip-path="url(#typeClip)">
    <text x="42" y="240" fill="#e6edf3" font-size="17" font-weight="700">{subtitle}</text>
  </g>
  <rect x="582" y="223" width="9" height="20" fill="#00f5ff">
    <animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/>
  </rect>

  <text x="42" y="274" fill="#8b9cc0" font-size="13">Building production full-stack systems with Java/Spring Boot, Python/FastAPI,</text>
  <text x="42" y="294" fill="#8b9cc0" font-size="13">React/TypeScript, AI/ML pipelines (Gemini, MCP, scikit-learn) &amp; AWS Cloud.</text>

  <!-- Bottom Telemetry Chips -->
  <rect x="42" y="314" width="154" height="26" rx="4" fill="#00f5ff" fill-opacity="0.10" stroke="#00f5ff" stroke-opacity="0.55"/>
  <text x="54" y="331" fill="#00f5ff" font-size="11.5" font-weight="700">FULL-STACK SYSTEMS</text>

  <rect x="206" y="314" width="142" height="26" rx="4" fill="#3b82f6" fill-opacity="0.12" stroke="#3b82f6" stroke-opacity="0.6"/>
  <text x="219" y="331" fill="#60a5fa" font-size="11.5" font-weight="700">AI / ML &amp; MCP</text>

  <rect x="358" y="314" width="156" height="26" rx="4" fill="#a855f7" fill-opacity="0.12" stroke="#a855f7" stroke-opacity="0.6"/>
  <text x="370" y="331" fill="#c084fc" font-size="11.5" font-weight="700">SPRING BOOT &amp; API</text>

  <rect x="524" y="314" width="134" height="26" rx="4" fill="#ff2e97" fill-opacity="0.12" stroke="#ff2e97" stroke-opacity="0.6"/>
  <text x="537" y="331" fill="#f472b6" font-size="11.5" font-weight="700">AWS &amp; DOCKER</text>

  <!-- Right Column: Terminal Neofetch Panel -->
  <rect x="688" y="60" width="276" height="280" rx="8" fill="#0d1326" stroke="#1e2d52" stroke-width="1.2"/>
  <line x1="688" y1="90" x2="964" y2="90" stroke="#1e2d52" stroke-width="1"/>
  <text x="704" y="79" fill="#00f5ff" font-size="12" font-weight="700">$ neofetch --karthik</text>

  <text x="704" y="116" fill="#00f5ff" font-size="12.5" font-weight="700">NAME</text>
  <text x="784" y="116" fill="#e6edf3" font-size="12.5">Karthikeyan V</text>

  <text x="704" y="142" fill="#3b82f6" font-size="12.5" font-weight="700">HANDLE</text>
  <text x="784" y="142" fill="#e6edf3" font-size="12.5">@Karthik-006-lgtm</text>

  <text x="704" y="168" fill="#a855f7" font-size="12.5" font-weight="700">DEGREE</text>
  <text x="784" y="168" fill="#e6edf3" font-size="12.5">B.Tech AI &amp; DS</text>

  <text x="704" y="194" fill="#ff2e97" font-size="12.5" font-weight="700">FOCUS</text>
  <text x="784" y="194" fill="#e6edf3" font-size="12.5">Full-Stack + AI</text>

  <text x="704" y="220" fill="#00f5ff" font-size="12.5" font-weight="700">STACK</text>
  <text x="784" y="220" fill="#e6edf3" font-size="12.5">Java • Py • TS</text>

  <text x="704" y="246" fill="#3b82f6" font-size="12.5" font-weight="700">CLOUD</text>
  <text x="784" y="246" fill="#e6edf3" font-size="12.5">AWS • Docker • CI</text>

  <text x="704" y="272" fill="#a855f7" font-size="12.5" font-weight="700">GRAD</text>
  <text x="784" y="272" fill="#e6edf3" font-size="12.5">2027 (CGPA 8.26)</text>

  <!-- Color swatches row -->
  <rect x="704" y="298" width="26" height="14" rx="2" fill="#00f5ff"/>
  <rect x="738" y="298" width="26" height="14" rx="2" fill="#3b82f6"/>
  <rect x="772" y="298" width="26" height="14" rx="2" fill="#a855f7"/>
  <rect x="806" y="298" width="26" height="14" rx="2" fill="#ff2e97"/>
  <rect x="840" y="298" width="26" height="14" rx="2" fill="#22d3ee"/>
  <rect x="874" y="298" width="26" height="14" rx="2" fill="#e6edf3"/>
  <text x="704" y="328" fill="#64748b" font-size="10.5">STATUS: OPEN TO SWE / AI ROLES</text>
</svg>
"""
    (UI_DIR / "hero-banner.svg").write_text(svg.strip() + "\n", encoding="utf-8")


SKILLS = [
    ("skill-java", "Java 17/24", "Backend Core", "#ff7b54", "JV"),
    ("skill-spring-boot", "Spring Boot", "REST & Security", "#4ade80", "SB"),
    ("skill-python", "Python", "APIs & AI/ML", "#38bdf8", "PY"),
    ("skill-fastapi", "FastAPI", "Async Microservices", "#00f5ff", "FA"),
    ("skill-typescript", "TypeScript", "Typed Frontend", "#3b82f6", "TS"),
    ("skill-react", "React 18/19", "Component UI", "#00f5ff", "RE"),
    ("skill-nodejs", "Node.js / Express", "MERN Services", "#34d399", "ND"),
    ("skill-tailwind", "Tailwind CSS", "Design Systems", "#22d3ee", "TW"),
    ("skill-postgresql", "PostgreSQL", "RDS & Alembic", "#60a5fa", "PG"),
    ("skill-mysql", "MySQL 8", "Relational JPA", "#38bdf8", "MY"),
    ("skill-mongodb", "MongoDB", "Mongoose Vault", "#4ade80", "MG"),
    ("skill-aws", "AWS Cloud", "EC2 • RDS • S3", "#fbbf24", "AW"),
    ("skill-docker", "Docker", "Multi-Stage Builds", "#3b82f6", "DK"),
    ("skill-scikit-learn", "scikit-learn", "ML Prediction", "#a855f7", "ML"),
    ("skill-gemini-ai", "Gemini & MCP", "AI Tooling", "#ff2e97", "AI"),
    ("skill-git-actions", "GitHub Actions", "CI/CD Pipelines", "#c084fc", "CI"),
]


def generate_skill_cards() -> None:
    w, h = 242, 68
    for slug, title, subtitle, accent, glyph in SKILLS:
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)} — {escape(subtitle)}">
  <title>{escape(title)} — {escape(subtitle)}</title>
  <defs>
    <pattern id="crt" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="{accent}" fill-opacity="0.04"/>
    </pattern>
  </defs>
  <style>
    text {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace; }}
  </style>
  <rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="8" fill="#0b1021" stroke="{accent}" stroke-opacity="0.65" stroke-width="1.4"/>
  <rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="8" fill="url(#crt)"/>
  <!-- Pixel corner notches -->
  <rect x="6" y="6" width="5" height="2" fill="{accent}"/>
  <rect x="6" y="6" width="2" height="5" fill="{accent}"/>
  <rect x="{w-11}" y="{h-8}" width="5" height="2" fill="{accent}"/>
  <rect x="{w-8}" y="{h-11}" width="2" height="5" fill="{accent}"/>
  <!-- Pixel icon badge -->
  <rect x="14" y="15" width="38" height="38" rx="6" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="33" y="39" text-anchor="middle" fill="{accent}" font-size="14" font-weight="800">{escape(glyph)}</text>
  <!-- Labels -->
  <text x="64" y="32" fill="#e6edf3" font-size="14" font-weight="700">{escape(title)}</text>
  <text x="64" y="49" fill="#8b9cc0" font-size="11">{escape(subtitle)}</text>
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
    for slug, title, handle, accent, glyph in CONNECTS:
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}: {escape(handle)}">
  <title>{escape(title)}: {escape(handle)}</title>
  <defs>
    <pattern id="crt" width="4" height="4" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="{accent}" fill-opacity="0.04"/>
    </pattern>
  </defs>
  <style>
    text {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace; }}
  </style>
  <rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="8" fill="#0b1021" stroke="{accent}" stroke-opacity="0.65" stroke-width="1.4"/>
  <rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="8" fill="url(#crt)"/>
  <rect x="14" y="15" width="42" height="38" rx="6" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.75" stroke-width="1.2"/>
  <text x="35" y="39" text-anchor="middle" fill="{accent}" font-size="13" font-weight="800">{escape(glyph)}</text>
  <text x="68" y="31" fill="#e6edf3" font-size="14.5" font-weight="700">{escape(title)}</text>
  <text x="68" y="49" fill="{accent}" font-size="11.5">{escape(handle)}</text>
  <text x="{w-20}" y="39" text-anchor="end" fill="{accent}" font-size="14" font-weight="700">&gt;</text>
</svg>
"""
        (UI_DIR / f"{slug}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def generate_footer_banner() -> None:
    w, h = 1000, 96
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Karthikeyan V — Pixel-Neon Footer">
  <title>Karthikeyan V — Pixel-Neon Footer</title>
  <defs>
    {SCANLINE_DEFS}
  </defs>
  <style>
    text {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace; }}
  </style>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="{PALETTE['bg']}" stroke="url(#neonBorder)" stroke-width="1.5"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" rx="10" fill="url(#crt)"/>
  {pixel_corners(w, h, pad=10, size=10)}
  <line x1="40" y1="24" x2="{w-40}" y2="24" stroke="url(#neonFlow)" stroke-width="1.5" stroke-dasharray="6 6"/>
  <text x="500" y="54" text-anchor="middle" fill="url(#neonFlow)" font-size="15" font-weight="700">KARTHIKEYAN V  //  FULL-STACK DEVELOPER  •  B.TECH AI &amp; DATA SCIENCE</text>
  <text x="500" y="76" text-anchor="middle" fill="#8b9cc0" font-size="11.5">Data &amp; cards automatically synchronized from real GitHub repositories via GitHub Actions</text>
</svg>
"""
    (UI_DIR / "footer-banner.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def main() -> None:
    generate_hero_banner()
    generate_skill_cards()
    generate_connect_cards()
    generate_footer_banner()
    print(f"Generated UI assets in {UI_DIR}: {len(list(UI_DIR.glob('*.svg')))} SVG files")


if __name__ == "__main__":
    main()
