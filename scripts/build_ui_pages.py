"""Render Markdown icon pages beside their PNG and SVG files."""

import html
import json
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
RENDERER = MarkdownIt("commonmark", {"html": True}).enable("table")


def label(name):
    """Labels are used in headings and links, so they should be
    human-readable and capitalized.

    Args:
        name (str): The icon name, which is also the filename
                    without extension.

    Returns:
        (str): The label for the icon, which is the name with hyphens
               replaced by spaces and the first letter capitalized.
    """
    return name.replace("-", " ").capitalize()


def table(headers, rows):
    """Keep generated Markdown tables aligned and readable in the editor."""
    widths = [
        max(3, len(header), *(len(row[i]) for row in rows))
        for i, header in enumerate(headers)
    ]

    def line(cells):
        return (
            "| "
            + " | ".join(cell.ljust(width) for cell, width in zip(cells, widths))
            + " |"
        )

    return "\n".join(
        [
            line(headers),
            line(["-" * width for width in widths]),
            *(line(row) for row in rows),
        ]
    )


def footer(depth):
    up = "../" * depth
    return (
        f"Icons by ![moodler]({up}branding/moodler/moodler-16.png) "
        f"[The Moodler]({up}../../). "
        f"See ![file]({up}file-icons/f/file-16.png) "
        f"[licence and attribution]({up}../../LICENSE).\n"
    )


def icon_markdown(icon, base):
    name = icon["name"]
    rows = []
    for file in icon["files"]:
        filename = Path(file["path"]).name
        preview = (
            f'<img src="{filename}" alt="{name}" height="{min(file["size"], 24)}">'
        )
        rows.append([preview, f"[{filename}]({filename})"])
    default = next(
        file for file in icon["files"] if file["size"] == 24 and file["type"] == "png"
    )
    url = base + default["path"]
    return "\n".join(
        [
            "",
            f"# ![]({name}-24.png) {label(name)}",
            "",
            '<a class="back" href="./"><img src="pages-16.png" alt="" width="16" height="16"> Back to UI icons</a>',
            "",
            "One icon design, available in the following sizes and formats.",
            "",
            "## Files",
            "",
            table(["Preview", "File"], rows),
            "",
            "## Use in Markdown",
            "",
            "```markdown",
            f"![{name}]({url})",
            "```",
            "",
            "## Use in HTML",
            "",
            "```html",
            f'<img src="{url}" alt="{name}" height="24">',
            "```",
            "",
            footer(1),
        ]
    )


def catalogue_markdown(icons, version):
    rows = []
    for icon in icons:
        name = icon["name"]
        files = " · ".join(
            f'[{file["size"]} {file["type"].upper()}]({Path(file["path"]).name})'
            for file in icon["files"]
        )
        rows.append(
            [f"![{name}]({name}-24.png)", f"[{label(name)}]({name}.html)", files]
        )
    return "\n".join(
        [
            "",
            "# UI icons",
            "",
            '<a class="back" href="../">',
            "",
            '<img src="pages-16.png" alt="" width="16" height="16">',
            "",
            " Back to the version catalogue</a>",
            "",
            "Interface icons for buttons, navigation and course information.",
            f"Version: **{version}**.",
            "",
            "Open an icon name for its sizes and copyable examples.",
            " Open a file to view the image directly.",
            "",
            table(["Preview", "Icon", "Files"], rows),
            "",
            footer(1),
        ]
    )


def render_page(markdown_path, title, depth, kind):
    """The Markdown is the page content; CSS and behaviour are shared assets."""
    assets = "../" * (depth + 2) + "src/"
    body = RENDERER.render(markdown_path.read_text(encoding="utf-8"))
    document = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} | Moodler Assets</title>
  <link rel="stylesheet" href="{assets}css/ui-icons-v1.css">
  <script src="{assets}js/ui-icons-v1.js" defer></script>
</head>
<body data-page="{kind}">
  <main>
{body}    <output id="copy-status" class="status" aria-live="polite"></output>
  </main>
</body>
</html>
"""
    markdown_path.with_suffix(".html").write_text(
        document, encoding="utf-8", newline="\n"
    )


def build():
    for version in ("1", "latest"):
        root = ROOT / "v" / version
        catalogue = json.loads((root / "catalogue.json").read_text(encoding="utf-8"))
        icons = sorted(
            (icon for icon in catalogue["icons"] if icon["category"] == "ui-icons"),
            key=lambda icon: icon["name"],
        )
        folder = root / "ui-icons"
        for icon in icons:
            for file in icon["files"]:
                if not (root / file["path"]).is_file():
                    raise FileNotFoundError(root / file["path"])
            page = folder / f'{icon["name"]}.md'
            page.write_text(
                icon_markdown(icon, catalogue["base"]), encoding="utf-8", newline="\n"
            )
            render_page(page, label(icon["name"]), 1, "icon")
        index = folder / "index.md"
        index.write_text(
            catalogue_markdown(icons, version), encoding="utf-8", newline="\n"
        )
        render_page(index, "UI icons", 1, "catalogue")
        print(
            f"v/{version}: {len(icons)} Markdown icon pages and category index rendered"
        )


if __name__ == "__main__":
    build()
