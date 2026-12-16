from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
MONTHS = (
    "ianuarie februarie martie aprilie mai iunie iulie august "
    "septembrie octombrie noiembrie decembrie"
).split()


def read_poem(path):
    header, _, verses = path.read_text(encoding="utf-8-sig").partition("\n")
    title, written = header.rsplit(" - ", 1)
    day, month, year = written.split()
    when = date(int(year), MONTHS.index(month.lower()) + 1, int(day))
    return when, path.with_suffix(".html").name, escape(title), written, verses.strip()


def write_page(path, title, content, navigation, date_html=""):
    prefix = "../" if path.parent != ROOT else ""
    script = '\n  <script defer src="../navigation.js"></script>' if prefix else ""
    page = f"""<!doctype html>
<html lang="ro">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <link rel="stylesheet" href="{prefix}style.css">{script}
</head>
<body class="poetry">
  <main>{date_html}
    <h1>{title}</h1>
{content}
    <nav>
{navigation}
    </nav>
  </main>
</body>
</html>
"""
    path.write_text(page, encoding="utf-8")


poems = sorted(read_poem(p) for p in (ROOT / "_poems").glob("*.txt"))
directory = ROOT / "poezii"
directory.mkdir(exist_ok=True)
items = []
for i, (when, filename, title, written, verses) in enumerate(poems):
    date_tag = f'<time datetime="{when}">{escape(written)}</time>'
    items.append(
        f'      <li><span aria-hidden="true">{i + 1}.</span> '
        f'<a href="poezii/{quote(filename)}">{title}</a> {date_tag}</li>'
    )
    lines = []
    for stanza in verses.split("\n\n"):
        text = "<br>\n        ".join(escape(stanza).splitlines())
        lines.append(f"      <p>{text}</p>")

    links = []
    if i > 0:
        previous = quote(poems[i - 1][1])
        links.append(f'<a href="{previous}" rel="prev" aria-label="Poezia precedentă" aria-keyshortcuts="ArrowLeft">&lt;</a>')
    links.append('<a href="../poezii.html">Poezii</a>')
    if i + 1 < len(poems):
        following = quote(poems[i + 1][1])
        links.append(f'<a href="{following}" rel="next" aria-label="Poezia următoare" aria-keyshortcuts="ArrowRight">&gt;</a>')
    navigation = "\n".join("      " + link for link in links)
    content = '    <div class="verses">\n' + "\n".join(lines) + "\n    </div>"
    write_page(directory / filename, title, content, navigation, "\n    " + date_tag)

listing = "    <ol reversed>\n" + "\n".join(reversed(items)) + "\n    </ol>"
write_page(ROOT / "poezii.html", "Poezii", listing, '      <a href="index.html">Acasă</a>')
