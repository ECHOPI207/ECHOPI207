#!/usr/bin/env python3
"""Rebuild assets/stats.svg from live numbers.

Public repos and contributions come from the GitHub API; the project and paper
counts are read out of README.md, so the card cannot drift from the table.
Run it with no arguments; GITHUB_TOKEN is used when it is set.
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

USER = "ECHOPI207"
ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "assets" / "stats.svg"
README = ROOT / "README.md"


def api(url: str, data: dict | None = None) -> dict:
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "stats-card")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def public_repos() -> int:
    return int(api(f"https://api.github.com/users/{USER}")["public_repos"])


def contributions_last_year(fallback: int) -> int:
    """Total contributions over the last year. Needs a token; keeps the
    previous number if the query cannot run, so the card never shows zero."""
    query = """
    query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar { totalContributions }
        }
      }
    }"""
    try:
        result = api(
            "https://api.github.com/graphql",
            {"query": query, "variables": {"login": USER}},
        )
        total = result["data"]["user"]["contributionsCollection"]
        return int(total["contributionCalendar"]["totalContributions"])
    except (urllib.error.URLError, KeyError, TypeError, ValueError) as exc:
        print(f"contributions: keeping {fallback} ({exc})", file=sys.stderr)
        return fallback


def readme_counts() -> tuple[int, int]:
    text = README.read_text(encoding="utf-8")
    projects = len(re.findall(r"^\| \*\*.+\|\s*\[repo\]\(", text, re.MULTILINE))
    papers = len(set(re.findall(r"https://doi\.org/\S+?(?=\)|\s)", text)))
    return projects, papers


def current_value(label: str) -> int:
    """The number currently shown above `label` in the card."""
    if not SVG.exists():
        return 0
    text = SVG.read_text(encoding="utf-8")
    pattern = r'font-weight="800"[^>]*>(\d+)</text>\s*<text[^>]*>' + re.escape(label)
    match = re.search(pattern, text)
    return int(match.group(1)) if match else 0


def tile(index: int, value: int, label: str) -> str:
    x = 30 + index * 285
    mid = x + 127
    begin = index * 0.2
    return (
        f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="0.8s" '
        f'begin="{begin:.1f}s" fill="freeze"/>\n'
        f'<rect x="{x}" y="24" width="255" height="92" rx="14" fill="#171233" stroke="#241d47"/>\n'
        f'<text x="{mid}" y="72" text-anchor="middle" font-family="Segoe UI, Helvetica, Arial, sans-serif" '
        f'font-size="34" font-weight="800" fill="#ffffff">{value}</text>\n'
        f'<text x="{mid}" y="98" text-anchor="middle" font-family="Segoe UI, Helvetica, Arial, sans-serif" '
        f'font-size="13" fill="#a49bc9">{label}</text></g>'
    )


def main() -> int:
    projects, papers = readme_counts()
    if projects == 0:
        print("no project rows found in README.md", file=sys.stderr)
        return 1
    tiles = [
        (public_repos(), "Public repos"),
        (contributions_last_year(current_value("Contributions")), "Contributions · last year"),
        (projects, "Executed projects"),
        (papers, "Peer-reviewed paper" if papers == 1 else "Peer-reviewed papers"),
    ]
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="140" viewBox="0 0 1200 140">\n'
        '<rect width="1200" height="140" rx="18" fill="#0d0a1f"/>'
        + "".join(tile(i, value, label) for i, (value, label) in enumerate(tiles))
        + "</svg>\n"
    )
    SVG.write_text(svg, encoding="utf-8")
    print(" · ".join(f"{label}: {value}" for value, label in tiles))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
