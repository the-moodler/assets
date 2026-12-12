"""Build Markdown icon pages and their shared-style HTML counterparts."""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def label(name):
    """Return a readable label for an icon filename."""
    return name.replace("-", " ").capitalize()


def table(headers, rows):
    """Format a Markdown table so columns line up in source files."""
    widths = [
        max(3, len(header), *(len(row[index]) for row in rows))
        for index, header in enumerate(headers)
    ]

    def line(cells):
        cells = [cell.replace("\n", " ") for cell in cells]
        return "| " + " | ".join(
            cell.ljust(width) for cell, width in zip(cells, widths)
        ) + " |"

    return "\n".join(
        [
            line(headers),
            line(["-" * width for width in widths]),
            *(line(row) for row in rows),
        ]
    )


def markdown_footer():
    return (
        'Icons by ![moodler](../branding/moodler/moodler-16.png) '
        '[The Moodler](../../../). See '
        '![file](../file-icons/f/file-16.png) '
        '[licence and attribution](../../../LICENSE).'
    )


def html_header(title, page_type="icon"):
    title = html.escape(title)
    return f'''<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title}</title>
    <link rel="stylesheet" href="../../../src/css/ui-icons-v1.css">
    <script src="../../../src/js/ui-icons-v1.js" defer></script>
</head>
<body data-page="{html.escape(page_type)}">
    <main>
'''


def html_footer():
    return '''
        <output id="copy-status" class="status" aria-live="polite"></output>
    </main>
</body>
</html>
'''


def icon_markdown(icon, version):
    name = icon["name"]
    title = label(name)
    rows = []
    for file in icon["files"]:
        filename = Path(file["path"]).name
        size = min(file["size"], 24)
        preview = f'<img src="{filename}" alt="{name}" height="{size}">'
        rows.append([preview, f"[{filename}]({filename})"])

    return "\n".join(
        [
            "---",
            f"title: {title}",
            "layout: ui-icons",
            "icon_page: icon",
            f"permalink: /v/{version}/ui-icons/{name}",
            "---",
            "",
            f"# [{name}]({name}-24.png)",
            "",
            '<a class="back" href="./"><img src="pages-16.png" alt="" '
            'width="16" height="16"> Back to UI icons</a>',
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
            f"![{name}]({name}-24.png)",
            "```",
            "",
            "## Use in HTML",
            "",
            "```html",
            f'<img src="{name}-24.png" alt="{name}" height="24">',
            "```",
            "",
            markdown_footer(),
            "",
        ]
    )


def icon_html(icon):
    name = icon["name"]
    title = label(name)
    rows = []
    for file in icon["files"]:
        filename = Path(file["path"]).name
        size = min(file["size"], 24)
        rows.append(
            "                <tr>\n"
            f'                    <td><img src="{filename}" alt="{name}" '
            f'height="{size}"></td>\n'
            f'                    <td><a href="{filename}">{filename}</a></td>\n'
            "                </tr>"
        )

    return (
        html_header(title)
        + f'''        <h1><a href="{name}-24.png">{name}</a></h1>
        <p><a class="back" href="./"><img src="pages-16.png" alt="" width="16" height="16"> Back to UI icons</a></p>
        <p>One icon design, available in the following sizes and formats.</p>

        <h2>Files</h2>
        <table>
            <thead>
                <tr>
                    <th scope="col">Preview</th>
                    <th scope="col">File</th>
                </tr>
            </thead>
            <tbody>
{chr(10).join(rows)}
            </tbody>
        </table>

        <h2>Use in Markdown</h2>
        <pre><code class="language-markdown">![{name}]({name}-24.png)
</code></pre>

        <h2>Use in HTML</h2>
        <pre><code class="language-html">&lt;img src="{name}-24.png" alt="{name}" height="24"&gt;
</code></pre>

        <p>Icons by <img src="../branding/moodler/moodler-16.png" alt="Moodler"> <a href="../../../">The Moodler</a>. See <img src="../file-icons/f/file-16.png" alt="File"> <a href="../../../LICENSE">licence and attribution</a>.</p>
'''
        + html_footer()
    )


def catalogue_markdown(icons, version):
    rows = []
    for icon in icons:
        name = icon["name"]
        files = " · ".join(
            f'[{file["size"]} {file["type"].upper()}]'
            f'({Path(file["path"]).name})'
            for file in icon["files"]
        )
        rows.append(
            [
                f"![{name}]({name}-24.png)",
                f"[{label(name)}]({name})",
                files,
            ]
        )

    return "\n".join(
        [
            "---",
            "title: UI icons",
            "layout: ui-icons",
            "icon_page: catalogue",
            f"permalink: /v/{version}/ui-icons/catalogue",
            "---",
            "",
            "# UI icons",
            "",
            '<a class="back" href="../"><img src="pages-16.png" alt="" '
            'width="16" height="16"> Back to the version catalogue</a>',
            "",
            "Interface icons for buttons, navigation and course information.",
            f"Version: **{version}**.",
            "",
            "Open an icon name for its sizes and copyable examples. "
            "Open a file to view the image directly.",
            "",
            table(["Preview", "Icon", "Files"], rows),
            "",
            markdown_footer(),
            "",
        ]
    )


def catalogue_html(icons, version):
    rows = []
    for icon in icons:
        name = icon["name"]
        files = " · ".join(
            f'<a href="{Path(file["path"]).name}">'
            f'{file["size"]} {file["type"].upper()}</a>'
            for file in icon["files"]
        )
        rows.append(
            "                <tr>\n"
            f'                    <td><img src="{name}-24.png" alt="{name}" '
            'height="24"></td>\n'
            f'                    <td><a href="{name}">{label(name)}</a></td>\n'
            f"                    <td>{files}</td>\n"
            "                </tr>"
        )

    return (
        html_header("UI icons", "catalogue")
        + f'''        <h1>UI icons</h1>
        <p><a class="back" href="../"><img src="pages-16.png" alt="" width="16" height="16"> Back to the version catalogue</a></p>
        <p>Interface icons for buttons, navigation and course information. Version: <strong>{html.escape(version)}</strong>.</p>
        <p>Open an icon name for its sizes and copyable examples. Open a file to view the image directly.</p>

        <table>
            <thead>
                <tr>
                    <th scope="col">Preview</th>
                    <th scope="col">Icon</th>
                    <th scope="col">Files</th>
                </tr>
            </thead>
            <tbody>
{chr(10).join(rows)}
            </tbody>
        </table>

        <p>Icons by <img src="../branding/moodler/moodler-16.png" alt="Moodler"> <a href="../../../">The Moodler</a>. See <img src="../file-icons/f/file-16.png" alt="File"> <a href="../../../LICENSE">licence and attribution</a>.</p>
'''
        + html_footer()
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
            name = icon["name"]
            (folder / f"{name}.md").write_text(
                icon_markdown(icon, version), encoding="utf-8", newline="\n"
            )
            (folder / f"{name}.html").write_text(
                icon_html(icon), encoding="utf-8", newline="\n"
            )

        (folder / "index.md").write_text(
            catalogue_markdown(icons, version), encoding="utf-8", newline="\n"
        )
        (folder / "index.html").write_text(
            catalogue_html(icons, version), encoding="utf-8", newline="\n"
        )
        print(f"v/{version}: {len(icons)} Markdown pages and HTML pages built")


if __name__ == "__main__":
    build()
