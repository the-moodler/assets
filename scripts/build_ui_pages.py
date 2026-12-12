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


def footer(version):
    return (
        f'Icons by ![moodler](https://the-moodler.github.io/assets/v/{version}/'
        'branding/moodler/moodler-16.png) '
        '[The Moodler](https://the-moodler.github.io/assets/). '
        f'See ![file](https://the-moodler.github.io/assets/v/{version}/'
        'file-icons/f/file-16.png) '
        '[licence and attribution](https://github.com/the-moodler/assets/blob/'
        'master/LICENSE).\n'
    )


def icon_markdown(icon, base, version):
    name = icon["name"]
    page_url = f"https://the-moodler.github.io/assets/v/{version}/ui-icons/"
    rows = []
    for file in icon["files"]:
        filename = Path(file["path"]).name
        url = base + file["path"]
        preview = f'<img src="{url}" alt="{name}" height="{min(file["size"], 24)}">'
        rows.append([preview, f"[{filename}]({url})"])
    default = next(
        file for file in icon["files"] if file["size"] == 24 and file["type"] == "png"
    )
    url = base + default["path"]
    return "\n".join(
        [
            "---",
            f"title: {label(name)} | Moodler Assets",
            "layout: ui-icons",
            f"permalink: /v/{version}/ui-icons/{name}/",
            "---",
            "",
            f"# ![]({base}ui-icons/{name}-24.png) {label(name)}",
            "",
            '<a class="back" href="' + page_url + '">',
            '<img src="https://the-moodler.github.io/assets/v/' + version
            + '/ui-icons/pages-16.png" alt="" width="16" height="16">',
            "Back to UI icons</a>",
            '<output id="copy-status" class="status" aria-live="polite"></output>',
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
            footer(version),
        ]
    )


def catalogue_markdown(icons, version):
    base = f"https://the-moodler.github.io/assets/v/{version}/ui-icons/"
    rows = []
    for icon in icons:
        name = icon["name"]
        files = " · ".join(
            f'[{file["size"]} {file["type"].upper()}]({base}{Path(file["path"]).name})'
            for file in icon["files"]
        )
        rows.append(
            [f"![{name}]({base}{name}-24.png)", f"[{label(name)}]({base}{name}/)", files]
        )
    back = (
        '<a class="back" href="https://the-moodler.github.io/assets/v/'
        + version
        + '/"><img src="https://the-moodler.github.io/assets/v/'
        + version
        + '/ui-icons/pages-16.png" alt="" width="16" height="16"> '
        "Back to the version catalogue</a>"
    )
    return "\n".join(
        [
            "---",
            f"title: UI icons | Moodler Assets {version}",
            "layout: ui-icons",
            f"permalink: /v/{version}/ui-icons/",
            "---",
            "",
            "# UI icons",
            "",
            back,
            '<output id="copy-status" class="status" aria-live="polite"></output>',
            "",
            "Interface icons for buttons, navigation and course information.",
            f"Version: **{version}**.",
            "",
            "Open an icon name for its sizes and copyable examples.",
            " Open a file to view the image directly.",
            "",
            table(["Preview", "Icon", "Files"], rows),
            "",
            footer(version),
        ]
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
                icon_markdown(icon, catalogue["base"], version),
                encoding="utf-8",
                newline="\n",
            )
        index = folder / "index.md"
        index.write_text(
            catalogue_markdown(icons, version), encoding="utf-8", newline="\n"
        )
        print(
            f"v/{version}: {len(icons)} Markdown icon pages and category index rendered"
        )


if __name__ == "__main__":
    build()
