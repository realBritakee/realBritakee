"""Draws the statistics cards of the profile README from public GitHub data."""
import html
import json
import os
import pathlib
import re
import sys
import urllib.request

USER = "realBritakee"
ROOT = pathlib.Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
# Kira Games tokens (kira-games/Design.md), the same as cards.py.
ORANGE, CARD, LINE, TEXT, MUTED = "#ff9500", "#1d1e22", "#303136", "#ffffff", "#9a9ba1"
QUERY = """query($login: String!) { user(login: $login) {
  followers { totalCount }
  contributionsCollection { totalCommitContributions contributionCalendar { totalContributions } }
  repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
    totalCount
    nodes { stargazerCount languages(first: 20) { edges { size node { name } } } }
  }
} }"""


def fetch(token):
    body = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
    request = urllib.request.Request(
        "https://api.github.com/graphql", data=body,
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(request, timeout=30) as response:
        reply = json.load(response)
    if reply.get("errors"):
        sys.exit(f"GitHub returned errors: {reply['errors']}")
    return reply["data"]["user"]


def summary(user):
    repos = user["repositories"]
    contributions = user["contributionsCollection"]
    return [
        ("Contributions, last year", contributions["contributionCalendar"]["totalContributions"]),
        ("Commits, last year", contributions["totalCommitContributions"]),
        ("Public repositories", repos["totalCount"]),
        ("Stars", sum(node["stargazerCount"] for node in repos["nodes"])),
        ("Followers", user["followers"]["totalCount"]),
    ]


def languages(user, limit=6):
    sizes = {}
    for node in user["repositories"]["nodes"]:
        for edge in node["languages"]["edges"]:
            name = edge["node"]["name"]
            sizes[name] = sizes.get(name, 0) + edge["size"]
    total = sum(sizes.values())
    if not total:
        return []
    top = sorted(sizes.items(), key=lambda item: item[1], reverse=True)[:limit]
    return [(name, 100 * size / total) for name, size in top]


def font_style():
    found = re.search(r"<style>.*?</style>", (ASSETS / "banner.svg").read_text(encoding="utf-8"), re.S)
    if not found:
        sys.exit("banner.svg holds no font style")
    return found.group(0)


def text(x, y, value, size, color, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}">{html.escape(str(value))}</text>')


def frame(title, body, style):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="440" height="220" viewBox="0 0 440 220" '
            f'role="img" aria-label="{title}">{style}'
            f'<rect x=".5" y=".5" width="439" height="219" rx="8" fill="{CARD}" stroke="{LINE}"/>'
            f'{text(20, 38, title, 19, ORANGE, 700)}{body}</svg>')


def stats_card(rows, style):
    body = ""
    for index, (label, value) in enumerate(rows):
        y = 76 + index * 30
        body += text(20, y, label, 14.5, MUTED) + text(420, y, value, 15, TEXT, 700, "end")
    return frame("GitHub statistics", body, style)


def languages_card(rows, style):
    body = ""
    for index, (name, share) in enumerate(rows):
        y = 70 + index * 25
        width = max(2, 200 * share / 100)
        body += text(20, y, name, 13.5, TEXT)
        body += f'<rect x="150" y="{y - 9}" width="200" height="8" rx="4" fill="{LINE}"/>'
        body += f'<rect x="150" y="{y - 9}" width="{width:.1f}" height="8" rx="4" fill="{ORANGE}"/>'
        body += text(420, y, f"{share:.1f}%", 13, MUTED, 400, "end")
    return frame("Most used languages", body, style)


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    user = fetch(token)
    style = font_style()
    cards = {"stats.svg": stats_card(summary(user), style),
             "languages.svg": languages_card(languages(user), style)}
    for name, content in cards.items():
        (ASSETS / name).write_text(content, encoding="utf-8", newline="\n")
    print("written:", ", ".join(cards))


if __name__ == "__main__":
    main()
