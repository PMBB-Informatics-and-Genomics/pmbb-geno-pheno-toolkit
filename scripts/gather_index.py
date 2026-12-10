#!/usr/bin/env python3
"""Collect facts about public pmbb-nf-toolkit pipelines into index.json and render the README table (no AI)."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml

ORG = "PMBB-Informatics-and-Genomics"
# Public repos that carry the topic but are not user-facing pipelines.
EXCLUDE = {"pmbb-nf-toolkit-sandbox"}


def gh(path: str, raw: bool = False):
    cmd = ["gh", "api", path] + (["-H", "Accept: application/vnd.github.raw"] if raw else [])
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        return None
    return p.stdout if raw else json.loads(p.stdout)


def is_listed(repo: dict) -> bool:
    return repo["name"] not in EXCLUDE and not repo.get("archived", False)


def build_entry(repo: dict, toolkit: dict, release: dict | None, run: dict | None) -> dict:
    return {"repo": repo["name"], "url": repo["html_url"],
            "display_name": toolkit.get("display_name"), "category": toolkit.get("category"),
            "description": toolkit.get("description"),
            "version": release["tag_name"] if release else None,
            "release_url": release["html_url"] if release else None,
            "doi": toolkit.get("doi"), "ci": run.get("conclusion") if run else None,
            "platforms_tested": toolkit.get("platforms_tested", [])}


START, END = "<!-- pipeline-index:start -->", "<!-- pipeline-index:end -->"
CI_BADGE = {"success": "passing", "failure": "failing"}


def _cell(value) -> str:
    """Make a value safe inside a Markdown table cell."""
    return str(value or "").replace("|", "\\|").replace("\n", " ")


def render_table(entries: list[dict]) -> str:
    rows = ["| Pipeline | Category | Description | Version | DOI | CI | Tested on |",
            "|---|---|---|---|---|---|---|"]
    for e in sorted(entries, key=lambda e: ((e.get("category") or ""), (e.get("display_name") or ""))):
        ver = f"[{e['version']}]({e['release_url']})" if e.get("version") else "unreleased"
        doi = f"[{e['doi']}](https://doi.org/{e['doi']})" if e.get("doi") else ""
        ci = CI_BADGE.get(e.get("ci"), e.get("ci") or "")
        rows.append(f"| [{_cell(e['display_name'])}]({e['url']}) | {_cell(e.get('category'))} "
                    f"| {_cell(e.get('description'))} | {ver} | {doi} | {ci} "
                    f"| {_cell(', '.join(e.get('platforms_tested') or []))} |")
    return "\n".join(rows) + "\n"


def splice(readme: str, table: str) -> str:
    if START not in readme or END not in readme:
        raise ValueError(f"README is missing the {START} / {END} markers")
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{table}{END}{tail}"


def main() -> int:
    found = gh(f"search/repositories?q=org:{ORG}+topic:pmbb-nf-toolkit+is:public+archived:false&per_page=100")
    if found is None:
        print("error: repository search failed", file=sys.stderr)
        return 1
    entries = []
    for repo in sorted(found["items"], key=lambda r: r["name"]):
        if not is_listed(repo):
            continue
        raw = gh(f"repos/{ORG}/{repo['name']}/contents/toolkit.yml", raw=True)
        if raw is None:  # legacy repo without toolkit.yml: stays in the hand-maintained table
            continue
        release = gh(f"repos/{ORG}/{repo['name']}/releases/latest")
        runs = gh(f"repos/{ORG}/{repo['name']}/actions/workflows/ci.yml/runs?branch=main&per_page=1")
        run = runs["workflow_runs"][0] if runs and runs.get("workflow_runs") else None
        entries.append(build_entry(repo, yaml.safe_load(raw) or {}, release, run))
    Path("index.json").write_text(json.dumps(entries, indent=2) + "\n")
    readme = Path("README.md")
    readme.write_text(splice(readme.read_text(), render_table(entries)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
