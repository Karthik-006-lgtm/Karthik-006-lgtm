# Project State — GitHub Profile Reconstruction (`Karthik-006-lgtm`)

> **Branch:** `feature/complete-profile-rebuild`  
> **Last Updated:** 2026-12-25  

---

## Phase Progress

| Phase | Description | Status |
|---|---|---|
| Phase 0 | Connect GitHub & inspect account access | Done |
| Phase 1 | Complete profile & all-repository audit (`docs/PROFILE_AUDIT.md`) | Done |
| Phase 2 | Reference design analysis (`https://github.com/lamiakajal`) | Done |
| Phase 3 | Evidence-based content strategy | Done |
| Phase 4 | Repository & profile architecture | Done |
| Phase 5 | Pixel-neon visual assets & actual portrait processing | Done |
| Phase 6 | Automated Python data & SVG generation pipeline | Done |
| Phase 7 | GitHub Actions workflows (data sync, validation, Pages deploy) | Done |
| Phase 8 | Browser visual verification across Desktop/Laptop/Tablet/Mobile | Done |
| Phase 9 | Push verified implementation to `feature/complete-profile-rebuild` | In Progress |
| Phase 10 | Deliver final report & await merge approval | Pending |

---

## Phase 8 — Visual Verification Summary

- **GitHub README Preview (1440x900):** All 32 SVG & PNG assets loaded HTTP 200 with zero broken images; verified Hero ASCII wordmark + neofetch panel, Pixel-CRT portrait + bio layout, 4x4 Skill grid, 2x3 Project cards, Live Telemetry Dashboard (`6` repos, `102` contributions, `96` commits, `2.49 MB` codebase), 6 Connect cards, and Footer banner.
- **Interactive Companion Site (`site/`):** Verified on Desktop (1440x900), Tablet (768x1024), and Mobile (390x844) with zero console errors, zero broken images, and zero horizontal overflow. Verified interactive `Pixel-CRT` / `HD Original` portrait toggle, `CRT: ON/OFF` toggle, and category filter buttons. Applied `white-space: nowrap` and footer flex-wrapping polish to keep `Live Demo ->` on a single line at narrow widths.

---

## Phase 2 — Reference Design Analysis (`lamiakajal`)

Inspecting `lamiakajal/lamiakajal` revealed the core engineering and visual principles that make it stand out on GitHub:

1. **Cohesive Dark Card System:** Full-width `1000px` viewBox modules on `#0d1117` dark canvases with glowing neon gradient borders (`#58a6ff` -> `#bc8cff` -> `#ff7bb0`).
2. **Modular Grid Proportions:**
   - Hero banner (`100%` width, terminal `user@github` identity card + ASCII wordmark + animated typing subtitle).
   - Skill badges in a balanced 4-column grid (`width="24%"`, `242x68` viewBox) with per-technology accent glow and icon.
   - Project cards in a clean 2-column grid (`width="48%"`, `450x226` viewBox) auto-generated from GitHub API data (`<!-- PROJECTS:START --> ... <!-- PROJECTS:END -->`).
   - Stats dashboard (`100%` width) auto-generated from live GitHub GraphQL/REST metrics.
   - Connect cards in a 3-column grid (`width="32%"`).
3. **GitHub-Native Compatibility:** Uses SMIL/CSS animations inside self-contained SVGs rendered via `<img>` tags, avoiding unsupported inline `<script>` or external `<style>` tags in `README.md`.
4. **Improvements for Karthik's Pixel-Neon Edition:**
   - Elevate the aesthetic to **Pixel-Neon Cyberpunk**: deep obsidian canvas (`#060913` / `#0b1020`), neon cyan (`#00f5ff`), electric blue (`#3b82f6`), purple (`#a855f7`), magenta (`#ff2e97`), subtle CRT scanlines, and crisp pixel-stepped corner brackets.
   - Use **authentic personal photography** (`myportfolio/about me photo.jpeg`) with both a crisp pixel-CRT raster treatment and an HD original fallback — never a generic avatar.
   - Balance custom visual modules with clean semantic Markdown/HTML instead of turning every text block into a decorative SVG.
   - Add a dedicated **Interactive GitHub Pages Companion Site (`site/`)** with real HTML/CSS/JS interactivity (live CRT toggle, portrait Pixel/HD switch, project category filter, responsive breakpoints).

---

## Phase 3 — Content Strategy (100% Evidence-Backed)

- **Identity:** Karthikeyan V (Karthik) — Full-Stack Developer | B.Tech Artificial Intelligence & Data Science (Class of 2027)
- **Engineering Positioning:** Builds end-to-end production web applications combining **Java / Spring Boot**, **Python / FastAPI**, **React / TypeScript**, **AI/ML services (Gemini API, scikit-learn, MCP)**, and **AWS cloud deployment (EC2, RDS, S3, DynamoDB, Docker)**.
- **Verified Featured Projects (6 public repos):**
  1. **CareerNova AI** (`Wipro-CPP-Project`) — FastAPI, React 19, TypeScript, PostgreSQL/RDS, AWS EC2, 92/92 pytest suite
  2. **Interview Prep MCP Platform** (`interviewMCP`) — Java 24, Spring Boot 3.5, FastAPI AI service, React/TS, 6 MCP tools, Docker, Vercel
  3. **Online Pharmacy Management System** (`pharmacy-management-system`) — Java 17, Spring Boot 3.2, Spring Security 6, MySQL 8, Razorpay, Leaflet/OSM
  4. **MedTwin AI Health Platform** (`personalized-medtwin-website`) — React, Node/Express, MongoDB, Flask/scikit-learn ML, Gemini AI, Streamlit
  5. **AI Fitness & Nutrition Planner** (`MINIPROJECT`) — Python, Flask, Gemini AI, scikit-learn calorie model, Docker, AWS DynamoDB/S3/ECS
  6. **Personal Portfolio 2026** (`myportfolio`) — HTML5, CSS3, ES6 JS, Web3Forms, GitHub Pages
- **Verified Contact Channels:** GitHub (`Karthik-006-lgtm`), LinkedIn (`karthikeyan-v-4b5a0836a`), Email (`kargmv009@gmail.com`), Portfolio (`karthik-006-lgtm.github.io/myportfolio/`), Instagram (`@006_white_ghost`).

---

## Phase 4 — Repository Architecture

```text
Karthik-006-lgtm/
├── README.md                          # GitHub-compatible Pixel-Neon profile README
├── assets/
│   ├── portrait/
│   │   ├── karthik-original.jpg       # Cropped high-res authentic portrait fallback
│   │   └── karthik-pixel-crt.png      # Crisp Pixel-CRT cyberpunk portrait
│   ├── ui/                            # Pixel-neon hero, portrait frame, skill & connect cards
│   ├── projects/                      # Auto-generated pixel-neon project cards
│   └── stats/                         # Auto-generated GitHub stats & language dashboard
├── data/
│   ├── projects.json                  # Structured public repo metadata (API-fetched + curated titles)
│   ├── project-overrides.json         # Verified display titles & architecture summaries for cryptic repo names
│   └── profile-stats.json             # Live GitHub profile, language & contribution stats
├── scripts/
│   ├── process_portrait.py            # Crops & generates Pixel-CRT + HD fallback portraits
│   ├── generate_ui_assets.py          # Generates Pixel-Neon hero, skill cards, portrait frame & connect cards
│   ├── fetch_github_data.py           # Fetches live GitHub API data -> data/*.json
│   ├── generate_dynamic_cards.py      # Generates project cards, stats dashboard & updates README markers
│   └── validate_profile.py            # Validates JSON schemas, local assets, SVGs & README links
├── site/                              # Interactive Pixel-Neon GitHub Pages companion website
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── docs/
│   ├── PROFILE_AUDIT.md
│   ├── PROJECT_STATE.md
│   ├── PROMPT_LOG.md
│   └── CHANGELOG.md
└── .github/
    └── workflows/
        ├── update-profile.yml         # Scheduled + manual data & card refresh (conditional commit)
        ├── validate-profile.yml       # Asset, schema & README integrity check on PR/push
        └── deploy-pages.yml           # GitHub Pages deployment for interactive companion site
```
