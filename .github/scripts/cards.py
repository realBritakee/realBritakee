"""Draws the banner and the project cards of the profile README in the Kira Games look.

Run with: python .github/scripts/cards.py
A new project or a changed status is one entry in PROJECTS; run the script again and commit the SVG files.
"""
import base64
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
FONT = pathlib.Path(__file__).resolve().parent / "fonts" / "saira.woff2"

# Kira Games tokens (kira-games/Design.md).
ACCENT, BG, PANEL, LINE, TEXT, MUTED = "#ffa400", "#16171a", "#1d1e22", "#303136", "#ffffff", "#9a9ba1"
STATUS = {
    "IN PROGRESS": "#f2b233",
    "WORKING": "#3ccf6e",
    "BETA": "#3ccf6e",
    "PARTIALLY WORKING": "#f2b233",
    "PAUSED": "#f0524f",
}
# Lucide "message-square", for a project without a picture.
CHAT_ICON = ("M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 "
             "2-2h16a2 2 0 0 1 2 2z")

PROJECTS = [
    ("kira-launcher", "Kira Launcher", ["Install, update and start the GTA VI", "PC runtimes in one place."],
     ["IN PROGRESS", "WORKING"], "kira.png"),
    ("kira-music", "Kira Music", ["A Windows desktop player for", "your own music files."],
     ["IN PROGRESS", "WORKING", "BETA"], "kira.png"),
    ("brita-host", "Brita Host", ["Run Minecraft Java servers on your", "own PC, with a modpack builder."],
     ["IN PROGRESS", "WORKING", "BETA"], "brita-host.png"),
    ("brita-essentials", "Brita Essentials", ["Nicknames, chat format and TAB", "list for NeoForge."],
     ["IN PROGRESS", "WORKING"], None),
    ("photon-reimagined", "Photon Reimagined", ["Shader pack, a reworked version", "of Photon by sixthsurge."],
     ["IN PROGRESS", "WORKING"], "photon-reimagined.png"),
    ("fallout-gunpack", "Fallout Gunpack", ["Fallout guns for every TaCZ version:", "Forge, NeoForge, Fabric, 1.18.2 to 26.3."],
     ["IN PROGRESS", "WORKING"], "fallout-gunpack.png"),
    ("voxy-neoforge", "Voxy NeoForge", ["Port of MCRcortex's Voxy, a", "far-distance rendering mod."],
     ["PAUSED", "WORKING"], "voxy-neoforge.png"),
    ("lost-cities-subways", "Lost Cities Subways", ["Create track subway tunnels for", "The Lost Cities."],
     ["PAUSED", "PARTIALLY WORKING"], "lost-cities-subways.png"),
]


def style():
    data = base64.b64encode(FONT.read_bytes()).decode()
    return (f"<style>@font-face{{font-family:'SairaX';font-weight:100 900;src:url(data:font/woff2;base64,{data}) "
            "format('woff2')}text{font-family:'SairaX',sans-serif}</style>")


def text(x, y, value, size, color, weight=400, anchor="start", spacing=None):
    extra = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'text-anchor="{anchor}"{extra}>{html.escape(value)}</text>')


def svg(width, height, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(label)}">{style()}{body}</svg>')


def icon(picture):
    if picture is None:
        return (f'<rect x="20" y="20" width="44" height="44" rx="8" fill="{ACCENT}" fill-opacity=".1" '
                f'stroke="{ACCENT}" stroke-opacity=".3"/><g transform="translate(30 30)" fill="none" '
                f'stroke="{ACCENT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
                f'<path d="{CHAT_ICON}"/></g>')
    data = base64.b64encode((ASSETS / "icons" / picture).read_bytes()).decode()
    kind = "jpeg" if picture.endswith(".jpg") else "png"
    return f'<image x="20" y="20" width="44" height="44" href="data:image/{kind};base64,{data}"/>'


def badges(names):
    body, x = "", 20
    for name in names:
        color = STATUS[name]
        width = 8 * len(name) + 24
        body += (f'<rect x="{x}" y="134" width="{width}" height="22" rx="4" fill="{color}" fill-opacity=".12" '
                 f'stroke="{color}" stroke-opacity=".45"/>')
        body += text(x + width / 2, 149.5, name, 12, color, 700, "middle")
        x += width + 8
    return body


def card(title, lines, status, picture):
    body = (f'<rect x=".5" y=".5" width="439" height="169" rx="8" fill="{PANEL}" stroke="{LINE}"/>'
            f'<rect x="1" y="20" width="3" height="44" fill="{ACCENT}"/>'
            f'{icon(picture)}{text(78, 49, title, 21, TEXT, 700)}')
    for index, line in enumerate(lines):
        body += text(20, 94 + 22 * index, line, 14.5, MUTED)
    body += badges(status)
    label = f"{title}: {' '.join(lines)} ({', '.join(status)})"
    return svg(440, 170, label, body)


def banner():
    lines = [
        ("M0 48H130L162 80H250", (250, 80)), ("M0 176H90L118 148H210", (210, 148)),
        ("M40 220V196L70 166H150", (150, 166)), ("M900 40H772L740 72H660", (660, 72)),
        ("M900 168H810L782 140H690", (690, 140)), ("M850 0V22L820 52H740", (740, 52)),
    ]
    body = f'<rect width="900" height="220" rx="8" fill="{BG}"/>'
    for path, (cx, cy) in lines:
        body += f'<path d="{path}" fill="none" stroke="{ACCENT}" stroke-opacity=".3" stroke-width="1.5"/>'
        body += f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{ACCENT}" fill-opacity=".7"/>'
    body += f'<rect x=".5" y=".5" width="899" height="219" rx="7.5" fill="none" stroke="{LINE}"/>'
    body += text(450, 117, "Britakee", 58, TEXT, 700, "middle")
    body += text(450, 154, "MINECRAFT MODS AND DESKTOP APPS", 16, MUTED, 600, "middle", "2")
    body += f'<rect x="418" y="172" width="64" height="3" fill="{ACCENT}"/>'
    return svg(900, 220, "Britakee, Minecraft mods and desktop apps", body)


def main():
    files = {"banner.svg": banner()}
    for name, title, lines, status, picture in PROJECTS:
        files[f"{name}.svg"] = card(title, lines, status, picture)
    for name, content in files.items():
        (ASSETS / name).write_text(content, encoding="utf-8", newline="\n")
    print("written:", ", ".join(files))


if __name__ == "__main__":
    main()
