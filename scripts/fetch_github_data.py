"""
Fetch real public GitHub profile & repository metadata for Karthik-006-lgtm
and write structured JSON to:
  - data/projects.json
  - data/profile-stats.json

Supports GITHUB_TOKEN env var (GitHub Actions / local), falling back to `gh auth token`
or unauthenticated GitHub REST API.
"""

from __future__ import annotations

import json
import os
import subprocess
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

USERNAME = os.getenv("GITHUB_USERNAME", "Karthik-006-lgtm")
API_BASE = "https://api.github.com"


def resolve_token() -> str | None:
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if token:
        return token.strip()
    try:
        res = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip()
    except Exception:
        pass
    return None


def gh_request(url: str, token: str | None, method: str = "GET", payload: dict | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-automation",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_contributions(username: str, token: str | None) -> dict[str, int]:
    if not token:
        return {"total_contributions": 0, "total_commits": 0, "total_prs": 0, "total_issues": 0}
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          totalIssueContributions
          contributionCalendar {
            totalContributions
          }
        }
      }
    }
    """
    try:
        resp = gh_request(
            f"{API_BASE}/graphql",
            token=token,
            method="POST",
            payload={"query": query, "variables": {"login": username}},
        )
        cc = resp.get("data", {}).get("user", {}).get("contributionsCollection", {})
        return {
            "total_contributions": int(cc.get("contributionCalendar", {}).get("totalContributions", 0)),
            "total_commits": int(cc.get("totalCommitContributions", 0)),
            "total_prs": int(cc.get("totalPullRequestContributions", 0)),
            "total_issues": int(cc.get("totalIssueContributions", 0)),
        }
    except Exception as exc:
        print(f"Warning: GraphQL contributions lookup failed ({exc}); using 0 fallback.")
        return {"total_contributions": 0, "total_commits": 0, "total_prs": 0, "total_issues": 0}


def main() -> None:
    token = resolve_token()
    overrides_path = DATA_DIR / "project-overrides.json"
    overrides: dict[str, dict[str, Any]] = (
        json.loads(overrides_path.read_text(encoding="utf-8")) if overrides_path.exists() else {}
    )

    user = gh_request(f"{API_BASE}/users/{USERNAME}", token)
    raw_repos = gh_request(f"{API_BASE}/users/{USERNAME}/repos?type=owner&per_page=100&sort=pushed", token)

    projects = []
    aggregate_languages: dict[str, int] = {}
    total_stars = 0
    total_forks = 0

    for repo in raw_repos:
        name = repo["name"]
        if repo.get("private") or repo.get("fork"):
            continue
        if name.lower() == USERNAME.lower():
            continue

        langs = gh_request(f"{API_BASE}/repos/{USERNAME}/{name}/languages", token)
        if not isinstance(langs, dict):
            langs = {}

        for lang, byte_count in langs.items():
            aggregate_languages[lang] = aggregate_languages.get(lang, 0) + int(byte_count)

        stars = int(repo.get("stargazers_count", 0))
        forks = int(repo.get("forks_count", 0))
        total_stars += stars
        total_forks += forks

        ov = overrides.get(name, {})
        live_url = (repo.get("homepage") or "").strip() or ov.get("live_url", "")
        summary = (repo.get("description") or "").strip() or ov.get(
            "summary", f"Open-source {repo.get('language') or 'software'} repository by {USERNAME}."
        )
        tags = repo.get("topics") or ov.get("tags") or ([repo["language"]] if repo.get("language") else [])

        projects.append(
            {
                "repo_name": name,
                "title": ov.get("title", name),
                "category": ov.get("category", repo.get("language") or "Software"),
                "accent": ov.get("accent", "#00f5ff"),
                "priority": int(ov.get("priority", 99)),
                "summary": summary,
                "tags": tags[:4],
                "primary_language": repo.get("language") or "Other",
                "languages": langs,
                "stars": stars,
                "forks": forks,
                "repo_url": repo["html_url"],
                "live_url": live_url,
                "default_branch": repo.get("default_branch", "main"),
                "created_at": repo.get("created_at", ""),
                "pushed_at": repo.get("pushed_at", ""),
            }
        )

    projects.sort(key=lambda p: (p["priority"], p["pushed_at"]), reverse=False)
    # Keep priority ascending; secondary sort by pushed_at descending for non-prioritized items
    projects.sort(key=lambda p: (p["priority"], -(datetime.fromisoformat(p["pushed_at"].replace("Z", "+00:00")).timestamp() if p["pushed_at"] else 0)))

    total_bytes = sum(aggregate_languages.values()) or 1
    top_languages = [
        {
            "name": lang,
            "bytes": count,
            "percent": round((count / total_bytes) * 100, 1),
        }
        for lang, count in sorted(aggregate_languages.items(), key=lambda kv: kv[1], reverse=True)
    ]

    contributions = fetch_contributions(USERNAME, token)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    projects_payload = {
        "username": USERNAME,
        "generated_at": now_iso,
        "count": len(projects),
        "projects": projects,
    }
    stats_payload = {
        "username": USERNAME,
        "name": (user.get("name") or "Karthikeyan V").strip(),
        "avatar_url": user.get("avatar_url", ""),
        "profile_url": user.get("html_url", f"https://github.com/{USERNAME}"),
        "created_at": user.get("created_at", ""),
        "public_repos": len(projects),
        "followers": int(user.get("followers", 0)),
        "following": int(user.get("following", 0)),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "total_code_bytes": sum(aggregate_languages.values()),
        "contributions": contributions,
        "top_languages": top_languages[:8],
        "generated_at": now_iso,
    }

    (DATA_DIR / "projects.json").write_text(json.dumps(projects_payload, indent=2) + "\n", encoding="utf-8")
    (DATA_DIR / "profile-stats.json").write_text(json.dumps(stats_payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote data/projects.json ({len(projects)} public projects) and data/profile-stats.json")


if __name__ == "__main__":
    main()
