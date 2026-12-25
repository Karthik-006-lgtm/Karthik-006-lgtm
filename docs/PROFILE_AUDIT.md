# GitHub Profile Audit — Karthikeyan V (`Karthik-006-lgtm`)

> **Audit Date:** 2026-12-25  
> **Account Audited:** [https://github.com/Karthik-006-lgtm](https://github.com/Karthik-006-lgtm)  
> **Profile Repository Target:** [https://github.com/Karthik-006-lgtm/Karthik-006-lgtm](https://github.com/Karthik-006-lgtm/Karthik-006-lgtm)  
> **Design Reference:** [https://github.com/lamiakajal](https://github.com/lamiakajal)

---

## 1. Current Profile Assessment

An authenticated inspection of the GitHub account `Karthik-006-lgtm` via the GitHub GraphQL and REST APIs revealed the following current state:

| Field | Current Value | Assessment |
|---|---|---|
| **Login** | `Karthik-006-lgtm` | Active account (created `2025-07-03`) |
| **Display Name** | `Karthikeyan ` (trailing whitespace) | Clean up trailing space or set to `Karthikeyan V` |
| **Profile README Repo** | `Karthik-006-lgtm/Karthik-006-lgtm` **does not exist** | **Critical Gap:** No special profile README is currently rendered on GitHub |
| **Bio** | Empty (`""`) | Missing positioning statement |
| **Company / Location / Website / X** | All `null` / empty | Missing portfolio link and contact visibility |
| **Pinned Repositories** | `0` pinned items | GitHub falls back to default ordering instead of curating strongest engineering work |
| **Followers / Following** | `0` followers / `2` following | Early-stage public presence |
| **Contributions (Last Year)** | `102` total contributions (`96` commit contributions) | Genuine, consistent multi-project development activity |
| **Repositories** | `7` total (`6` public, `1` private) | Substantial full-stack & AI/ML engineering portfolio, but **none have GitHub descriptions or topics set** |

---

## 2. Complete Repository Inventory

All 7 repositories owned by `Karthik-006-lgtm` were inspected (metadata, language bytes, full file trees, manifests, READMEs, commits, and GitHub Actions workflows):

| # | Repository | Visibility | Primary Language | All Languages (by bytes) | Files | Workflows | Live URL | Last Pushed |
|---|---|---|---|---|---:|---:|---|---|
| 1 | [`Wipro-CPP-Project`](https://github.com/Karthik-006-lgtm/Wipro-CPP-Project) | Public | TypeScript | TypeScript (502 KB), Python (432 KB), CSS (27 KB), HTML, Mako | 94 | 3 | [GitHub Pages](https://karthik-006-lgtm.github.io/Wipro-CPP-Project/) + AWS EC2 | `2026-10-14` |
| 2 | [`interviewMCP`](https://github.com/Karthik-006-lgtm/interviewMCP) | Public | Java | Java (295 KB), TypeScript (203 KB), Python (84 KB), CSS (10 KB), Dockerfile, JS, HTML | 171 | 0 | [interview-mcp.vercel.app](https://interview-mcp.vercel.app) | `2026-06-27` |
| 3 | [`pharmacy-management-system`](https://github.com/Karthik-006-lgtm/pharmacy-management-system) | Public | Java | Java (324 KB), HTML (292 KB), JavaScript (6 KB), CSS (5 KB) | 169 | 1 | — | `2026-08-03` |
| 4 | [`personalized-medtwin-website`](https://github.com/Karthik-006-lgtm/personalized-medtwin-website) | Public | JavaScript | JavaScript (187 KB), Python (74 KB), Batchfile, Mermaid, HTML, Shell, CSS | 85 | 0 | — | `2026-01-25` |
| 5 | [`MINIPROJECT`](https://github.com/Karthik-006-lgtm/MINIPROJECT) | Public | Python | Python (49 KB), JavaScript (10 KB), HTML (5 KB), CSS (4 KB), Dockerfile | 24 | 0 | — | `2026-10-29` |
| 6 | [`myportfolio`](https://github.com/Karthik-006-lgtm/myportfolio) | Public | CSS | CSS (39 KB), HTML (38 KB), JavaScript (8 KB) | 8 | 1 | [karthik-006-lgtm.github.io/myportfolio](https://karthik-006-lgtm.github.io/myportfolio/) | `2026-09-06` |
| 7 | `personal-website` | **Private** | TypeScript | TypeScript (820 KB), CSS (387 KB), JavaScript (101 KB), Python (48 KB), HTML | 250 | 1 | Vercel (private personal gift app) | `2026-11-24` |

> **Privacy Note:** `personal-website` is a private personal/birthday web application ("My Blue Moon"). It is excluded from public project showcases to respect privacy, though its technical stack (React 19, TypeScript, Vite, Three.js, Express, Vercel Serverless) confirms strong frontend/3D WebGL capability.

---

## 3. Project-by-Project Analysis

### 3.1 `Wipro-CPP-Project` — **CareerNova AI** (Flagship Full-Stack + Cloud + AI)
- **Category:** Enterprise Full-Stack + AI + Cloud Infrastructure
- **What it actually is:** Despite the generic repository name (`Wipro-CPP-Project`), inspecting `README.md`, `backend/app/main.py`, and `frontend/package.json` reveals **CareerNova AI** — a full-stack career intelligence, resume analysis, coding, and interview preparation platform built as a Wipro CPP capstone project.
- **Verified Stack:**
  - **Frontend:** React 19, TypeScript 5.7, Vite 6.2, Lucide React
  - **Backend:** FastAPI, Uvicorn, Pydantic v2, SQLAlchemy 2.0, Alembic migrations, PostgreSQL (`psycopg`), `pypdf`, `python-docx`, `reportlab`, `pytest` (92/92 tests documented passing)
  - **Cloud & DevOps:** AWS EC2 (`ap-south-1`), AWS RDS PostgreSQL, GitHub Pages, GitHub Actions (`ci.yml`, `deploy.yml`)
- **Substantiality:** High (94 files, versioned API `/api/v1/*` with auth, coding, companies, interview, profile, records, resumes, assistant endpoints, automated CI/CD).

### 3.2 `interviewMCP` — **Interview Prep MCP Platform** (Flagship Polyglot Full-Stack + AI/MCP)
- **Category:** Polyglot Microservices + Model Context Protocol (MCP) + AI
- **What it actually is:** A 3-service AI interview preparation platform with a custom **Model Context Protocol (MCP)** tool catalog (`6` runnable MCP tools: `resume_tool`, `interview_tool`, `company_tool`, `grammar_tool`, `speech_tool`, `recommendation_tool`) and a standalone JSON-RPC stdio MCP runtime (`mcp-tools/runtime_server.py`).
- **Verified Stack:**
  - **Backend:** Java 24, Spring Boot 3.5.14, Spring Security + JWT (`jjwt`), Spring Data JPA, WebFlux, PostgreSQL / H2, Maven
  - **AI Microservice:** Python, FastAPI, Uvicorn, Pydantic, NLP/Grammar/Speech services
  - **Frontend:** React 18.3, TypeScript 5.5, Vite 5.3, Tailwind CSS, React Router, Axios
  - **Containerization / Deployment:** Multi-stage Dockerfiles, `docker-compose.yml`, Vercel (`https://interview-mcp.vercel.app`)
- **Substantiality:** High (171 files, multi-service architecture, live frontend deployment).
- **Repo Hygiene Note:** Contains committed `__pycache__/*.pyc` files and `.env` files — worth cleaning up in that repo later.

### 3.3 `pharmacy-management-system` — **Online Pharmacy Management System** (Flagship Enterprise Java Backend)
- **Category:** Full-Stack Enterprise Java / Healthcare E-Commerce
- **What it actually is:** A multi-role healthcare & pharmacy e-commerce platform with role-based access control, inventory & prescription workflows, Razorpay payment gateway integration, Leaflet + OpenStreetMap delivery tracking, password reset email delivery, and PDF invoice generation.
- **Verified Stack:**
  - **Backend:** Java 17, Spring Boot 3.2.0, Spring Security 6, Spring Data JPA, Spring Mail, MySQL 8
  - **Frontend:** Thymeleaf, Bootstrap 5.3, JavaScript, Leaflet.js + OpenStreetMap
  - **Integrations & CI:** Razorpay Payment Gateway, GitHub Actions (`build.yml`), Maven
- **Substantiality:** High (169 files, 20+ controllers, active commit history with production-readiness audit).

### 3.4 `personalized-medtwin-website` — **MedTwin AI Health Monitoring Platform** (Full-Stack + ML + Data App)
- **Category:** Full-Stack MERN + Python ML Microservice + Streamlit
- **What it actually is:** An AI-powered Digital Medical Twin & health monitoring platform supporting manual vitals + OTP-secured device sync, scikit-learn health risk predictions, Gemini-powered chatbot, OCR medical document vault (`tesseract.js`, `pdf-parse`, `sharp`), occupation-based nutrition recommendations, and a parallel Streamlit analytics dashboard.
- **Verified Stack:**
  - **Frontend:** React 18, Vite, Tailwind CSS, Recharts, Lucide React
  - **Backend:** Node.js, Express 4, MongoDB + Mongoose, JWT + bcryptjs, Helmet, Multer, Google Generative AI SDK, Tesseract.js
  - **ML & Analytics:** Python, Flask, scikit-learn, NumPy, Joblib, Streamlit, Pandas, Plotly
- **Substantiality:** High (85 files, monorepo workspaces across `frontend`, `backend`, `ml-service`, and `streamlit-app`).

### 3.5 `MINIPROJECT` — **AI Fitness & Nutrition Planner** (AI/ML + AWS Cloud)
- **Category:** AI/ML Web Application + AWS Deployment
- **What it actually is:** A Flask + Gemini AI fitness and nutrition planner with BMR/calorie calculation, a trained scikit-learn calorie predictor (`train_model.py`, `ml_predictor.py`, `calorie_predictor.pkl`), and AWS DynamoDB + S3 + Docker/ECS Fargate deployment automation scripts.
- **Verified Stack:** Python, Flask, Google Gemini API (`google-generativeai`), scikit-learn, AWS (`boto3`, DynamoDB, S3, ECS Fargate), Docker, Vanilla HTML/CSS/JS.
- **Substantiality:** Medium (24 files; clean vertical slice, but repo name `MINIPROJECT` is non-descriptive and lacks a root `README.md`).

### 3.6 `myportfolio` — **Personal Portfolio 2026** (Frontend Showcase)
- **Category:** Static Frontend Portfolio
- **What it actually is:** Personal portfolio website hosted on GitHub Pages featuring a video background, 3-column About Me layout, verified personal portrait (`about me photo.jpeg`), downloadable resume (`karthik_cts_resume.pdf`), project cards, and Web3Forms contact form.
- **Verified Stack:** HTML5, Vanilla CSS3, ES6+ JavaScript, Web3Forms API, GitHub Pages.
- **Verified Personal Details Found in `myportfolio`:**
  - Name: **Karthikeyan V**
  - Email: `kargmv009@gmail.com`
  - LinkedIn: [linkedin.com/in/karthikeyan-v-4b5a0836a](https://www.linkedin.com/in/karthikeyan-v-4b5a0836a)
  - Instagram: [@006_white_ghost](https://www.instagram.com/006_white_ghost/)
  - Portfolio URL: [karthik-006-lgtm.github.io/myportfolio](https://karthik-006-lgtm.github.io/myportfolio/)
  - Academic highlights: B.Tech AI & Data Science (Class of 2027, CGPA 8.26), 1st Place Hackathon Winner, 1 Research Publication.
- **Bug Found in `myportfolio/index.html`:** The GitHub card links to `https://github.com/Karthik-006-Igtm` (capital `I` instead of lowercase `l` in `lgtm`).

---

## 4. Verified Technology Inventory

Every technology listed below is directly evidenced in repository manifests (`package.json`, `pom.xml`, `requirements.txt`, `Dockerfile`, workflows):

- **Languages:** Java (17 / 24), Python (3.11 / 3.14), TypeScript, JavaScript (ES6+), HTML5, CSS3, SQL
- **Frontend:** React (18 / 19), Vite, Tailwind CSS, Bootstrap 5, Thymeleaf, Recharts, Plotly, Leaflet.js, Three.js, Lucide Icons
- **Backend & APIs:** Spring Boot (3.2 / 3.5), Spring Security (JWT), FastAPI, Node.js, Express, Flask, REST APIs, Model Context Protocol (MCP)
- **AI / ML & Data:** scikit-learn, NumPy, Pandas, Google Gemini API, Streamlit, NLP / Speech-to-Text Services, Tesseract.js OCR
- **Databases & ORMs:** PostgreSQL, MySQL 8, MongoDB, Mongoose, SQLAlchemy, Alembic, Spring Data JPA, H2, AWS DynamoDB
- **Cloud, DevOps & Tooling:** AWS (EC2, RDS, S3, DynamoDB, ECS Fargate), Docker, Docker Compose, GitHub Actions, GitHub Pages, Vercel, Maven, Git, pytest

---

## 5. Strongest Projects (Recommended for Featuring)

1. **CareerNova AI** (`Wipro-CPP-Project`) — Full-Stack + AI + AWS Cloud (FastAPI, React 19, TypeScript, PostgreSQL/RDS, EC2, CI/CD, 92 tests)
2. **Interview Prep MCP Platform** (`interviewMCP`) — Polyglot Microservices + MCP AI Tools (Spring Boot 3.5/Java 24, FastAPI, React/TS, Docker, 6 MCP tools, Live on Vercel)
3. **Online Pharmacy Management System** (`pharmacy-management-system`) — Enterprise Java Full-Stack (Spring Boot 3.2, Spring Security 6, MySQL 8, Razorpay, Leaflet Maps)
4. **MedTwin AI Health Platform** (`personalized-medtwin-website`) — Full-Stack MERN + ML Microservice (React, Express, MongoDB, Flask/scikit-learn, Gemini AI, Streamlit)
5. **AI Fitness & Nutrition Planner** (`MINIPROJECT`) — AI/ML + AWS Serverless/Containerized App (Flask, Gemini AI, scikit-learn, Docker, DynamoDB/S3)
6. **Personal Portfolio 2026** (`myportfolio`) — Interactive Frontend Showcase (HTML5, CSS3, JS, Web3Forms, GitHub Pages)

---

## 6. Existing Content Problems & Missing Information

1. **No Profile Repository (`Karthik-006-lgtm/Karthik-006-lgtm`):** Visitors to `github.com/Karthik-006-lgtm` see no README, no bio, no skills summary, and no curated projects.
2. **Zero Repository Descriptions & Topics:** All 6 public repositories have `description: null` and `repositoryTopics: []`, making them harder to understand in GitHub search and automated cards.
3. **Non-Descriptive Repository Names:** `Wipro-CPP-Project` hides **CareerNova AI**, and `MINIPROJECT` hides **AI Fitness & Nutrition Planner**. Project cards must surface their real project titles and verified architectures.
4. **Zero Pinned Repositories:** Profile relies on GitHub's default sort rather than showcasing flagship full-stack & AI projects.
5. **Trailing Space in GitHub Name & Empty Profile Metadata:** `name` is `"Karthikeyan "`, `bio` is empty, `blog` is empty.

---

## 7. Existing Asset Inspection

- **Profile Repository Assets:** None exist yet (no broken/duplicate/unused SVGs in `Karthik-006-lgtm/Karthik-006-lgtm` because the repo has not been created yet).
- **Verified Personal Portrait Found:** `Karthik-006-lgtm/myportfolio/about me photo.jpeg` (187 KB, crisp outdoor portrait photograph of Karthik). This authentic photograph will be cropped, pixel/CRT-treated for the cyberpunk aesthetic, and backed by a high-resolution original fallback.
- **Broken Link Found in External Repo (`myportfolio`):** `https://github.com/Karthik-006-Igtm` (capital `I` typo). We will strictly use `https://github.com/Karthik-006-lgtm` everywhere.

---

## 8. Opportunities for Improvement & Recommended Profile Architecture

1. **Create the `Karthik-006-lgtm/Karthik-006-lgtm` Profile Repository** with a cohesive **Pixel-Neon Cyberpunk** visual system inspired by `lamiakajal`:
   - Dark cyberpunk surfaces (`#070914`, `#0D1124`), neon cyan (`#00F5FF`), electric blue (`#3B82F6`), purple (`#A855F7`), magenta (`#FF2E97`), subtle CRT scanlines, crisp pixel-stepped corners, and consistent monospace/pixel typography.
2. **GitHub-Native README + Interactive Portfolio Website Separation:**
   - **GitHub Profile `README.md`:** 100% GitHub-compatible Markdown + HTML + high-craft custom SVG/PNG visual modules (no unsupported inline JS/CSS).
   - **Interactive GitHub Pages Companion Site (`site/`):** Full HTML/CSS/JS interactive pixel-neon profile experience with live CRT scanlines, animated neon borders, interactive portrait toggle (Pixel-CRT vs. HD Original), filterable project cards backed by `data/projects.json`, and live stats from `data/profile-stats.json`.
3. **Automated Python Data & Asset Pipeline (`scripts/`):**
   - Fetch real public repository metadata and language/contribution stats via GitHub API -> `data/projects.json` and `data/profile-stats.json`.
   - Deterministically generate pixel-neon project cards, GitHub stats dashboard, and language/activity visuals from real data.
   - Validate JSON schemas, verify all local image paths and README links, and fail CI on any broken asset.
4. **GitHub Actions Automation (`.github/workflows/`):**
   - Scheduled + manual profile data & SVG refresh workflow (with conditional commit to prevent empty loops).
   - Asset, data, and Markdown validation workflow on PRs/pushes.
   - GitHub Pages deployment workflow for the interactive companion site.
