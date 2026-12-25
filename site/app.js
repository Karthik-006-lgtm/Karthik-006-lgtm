const SKILLS = [
  { title: "Java 17/24", sub: "Backend Core", accent: "#ff7b54", glyph: "JV" },
  { title: "Spring Boot", sub: "REST & Security", accent: "#4ade80", glyph: "SB" },
  { title: "Python", sub: "APIs & AI/ML", accent: "#38bdf8", glyph: "PY" },
  { title: "FastAPI", sub: "Async Microservices", accent: "#00f5ff", glyph: "FA" },
  { title: "TypeScript", sub: "Typed Frontend", accent: "#3b82f6", glyph: "TS" },
  { title: "React 18/19", sub: "Component UI", accent: "#00f5ff", glyph: "RE" },
  { title: "Node.js / Express", sub: "MERN Services", accent: "#34d399", glyph: "ND" },
  { title: "Tailwind CSS", sub: "Design Systems", accent: "#22d3ee", glyph: "TW" },
  { title: "PostgreSQL", sub: "RDS & Alembic", accent: "#60a5fa", glyph: "PG" },
  { title: "MySQL 8", sub: "Relational JPA", accent: "#38bdf8", glyph: "MY" },
  { title: "MongoDB", sub: "Mongoose Vault", accent: "#4ade80", glyph: "MG" },
  { title: "AWS Cloud", sub: "EC2 • RDS • S3", accent: "#fbbf24", glyph: "AW" },
  { title: "Docker", sub: "Multi-Stage Builds", accent: "#3b82f6", glyph: "DK" },
  { title: "scikit-learn", sub: "ML Prediction", accent: "#a855f7", glyph: "ML" },
  { title: "Gemini & MCP", sub: "AI Tooling", accent: "#ff2e97", glyph: "AI" },
  { title: "GitHub Actions", sub: "CI/CD Pipelines", accent: "#c084fc", glyph: "CI" },
];

const LANG_COLORS = {
  Java: "#ff7b54",
  TypeScript: "#3b82f6",
  Python: "#00f5ff",
  JavaScript: "#facc15",
  HTML: "#ff2e97",
  CSS: "#a855f7",
  Dockerfile: "#22d3ee",
  Shell: "#4ade80",
};

function renderSkills() {
  const grid = document.getElementById("skillsGrid");
  grid.innerHTML = SKILLS.map(
    (s) => `
    <div class="skill-card" style="--accent:${s.accent}">
      <div class="skill-glyph">${s.glyph}</div>
      <div>
        <strong>${s.title}</strong>
        <small>${s.sub}</small>
      </div>
    </div>`
  ).join("");
}

function setupInteractiveControls() {
  const crtToggle = document.getElementById("crtToggle");
  crtToggle.addEventListener("click", () => {
    const enabled = document.body.classList.toggle("crt-enabled");
    crtToggle.textContent = enabled ? "CRT: ON" : "CRT: OFF";
    crtToggle.setAttribute("aria-pressed", String(enabled));
  });

  const img = document.getElementById("portraitImg");
  const btnPixel = document.getElementById("btnPixel");
  const btnOriginal = document.getElementById("btnOriginal");
  const caption = document.querySelector(".portrait-caption");

  btnPixel.setAttribute("aria-pressed", "true");
  btnOriginal.setAttribute("aria-pressed", "false");

  btnPixel.addEventListener("click", () => {
    img.src = img.dataset.pixel;
    img.alt = "Karthikeyan V — Multi-Colour Pixel-ASCII Terminal Portrait";
    btnPixel.classList.add("active");
    btnOriginal.classList.remove("active");
    btnPixel.setAttribute("aria-pressed", "true");
    btnOriginal.setAttribute("aria-pressed", "false");
    if (caption) caption.textContent = "Multi-Colour Pixel-ASCII Terminal Portrait · Authentic photo source";
  });

  btnOriginal.addEventListener("click", () => {
    img.src = img.dataset.original;
    img.alt = "Karthikeyan V — HD Original Photograph";
    btnOriginal.classList.add("active");
    btnPixel.classList.remove("active");
    btnOriginal.setAttribute("aria-pressed", "true");
    btnPixel.setAttribute("aria-pressed", "false");
    if (caption) caption.textContent = "HD Original Photograph · Authentic unedited portrait";
  });
}

let allProjects = [];

function renderProjects(filter = "all") {
  const grid = document.getElementById("projectsGrid");
  const list =
    filter === "all"
      ? allProjects
      : allProjects.filter((p) => {
          const hay = `${p.category} ${p.primary_language} ${(p.tags || []).join(" ")}`.toLowerCase();
          return hay.includes(filter.toLowerCase());
        });

  if (!list.length) {
    grid.innerHTML = `<div class="panel loading-box">No projects matched filter "${filter}".</div>`;
    return;
  }

  grid.innerHTML = list
    .map((p) => {
      const accent = p.accent || "#00f5ff";
      const tags = (p.tags || [])
        .map((t) => `<span class="proj-tag">${t}</span>`)
        .join("");
      const liveLink = p.live_url
        ? `<a href="${p.live_url}" target="_blank" rel="noopener noreferrer">Live Demo -&gt;</a>`
        : "";
      return `
      <article class="project-card" style="--accent:${accent}">
        <div>
          <div class="proj-meta">
            <span class="proj-cat">${p.category}</span>
            <span class="proj-repo">${p.repo_name}</span>
          </div>
          <h3>${p.title}</h3>
          <p>${p.summary}</p>
        </div>
        <div class="proj-tags">${tags}</div>
        <div class="proj-foot">
          <span class="muted">${p.primary_language} · Updated ${(p.pushed_at || "").slice(0, 10)}</span>
          <div class="proj-links">
            ${liveLink}
            <a href="${p.repo_url}" target="_blank" rel="noopener noreferrer">Source</a>
          </div>
        </div>
      </article>`;
    })
    .join("");
}

function renderTelemetry(stats) {
  const statsRow = document.getElementById("statsRow");
  const contrib = stats.contributions?.total_contributions ?? 0;
  const commits = stats.contributions?.total_commits ?? 0;
  const codeMb = ((stats.total_code_bytes || 0) / (1024 * 1024)).toFixed(2);

  statsRow.innerHTML = `
    <div class="stat-box"><span>PUBLIC REPOS</span><strong>${stats.public_repos}</strong><small>Verified Full-Stack &amp; AI</small></div>
    <div class="stat-box"><span>CONTRIBUTIONS</span><strong>${contrib}</strong><small>Past 12 Months</small></div>
    <div class="stat-box"><span>COMMITS</span><strong>${commits}</strong><small>Live GitHub API</small></div>
    <div class="stat-box"><span>PUBLIC CODEBASE</span><strong>${codeMb} MB</strong><small>Across Public Repos</small></div>
  `;

  document.getElementById("syncStamp").textContent = `Synced ${(stats.generated_at || "").slice(0, 10)} UTC`;

  const langs = (stats.top_languages || []).slice(0, 6);
  const totalPct = langs.reduce((acc, l) => acc + l.percent, 0) || 100;

  document.getElementById("langBar").innerHTML = langs
    .map((l) => {
      const color = LANG_COLORS[l.name] || "#00f5ff";
      return `<div style="width:${(l.percent / totalPct) * 100}%;background:${color}" title="${l.name}: ${l.percent}%"></div>`;
    })
    .join("");

  document.getElementById("langLegend").innerHTML = langs
    .map((l) => {
      const color = LANG_COLORS[l.name] || "#00f5ff";
      return `<div class="lang-item"><span class="lang-swatch" style="background:${color}"></span><strong>${l.name}</strong><span class="muted">${l.percent}%</span></div>`;
    })
    .join("");
}

async function fetchJsonWithFallback(paths) {
  for (const url of paths) {
    try {
      const res = await fetch(url);
      if (res.ok) return await res.json();
    } catch (_) {}
  }
  throw new Error(`Could not load ${paths.join(", ")}`);
}

async function init() {
  renderSkills();
  setupInteractiveControls();

  document.querySelectorAll(".filter-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderProjects(btn.dataset.filter);
    });
  });

  try {
    const [projData, statsData] = await Promise.all([
      fetchJsonWithFallback(["../data/projects.json", "./data/projects.json"]),
      fetchJsonWithFallback(["../data/profile-stats.json", "./data/profile-stats.json"]),
    ]);
    allProjects = projData.projects || [];
    renderProjects("all");
    renderTelemetry(statsData);
  } catch (err) {
    document.getElementById("projectsGrid").innerHTML =
      `<div class="panel loading-box">Could not load live JSON data (${err.message}).</div>`;
  }
}

init();
