"""Update the "Book example" column of README.md with links into the book's HTML preview.

Usage: python tools/book_links.py <path to open-optimization-or-book checkout>

For every model row in the README table, finds the examples in html/ that link
to the model's PuLP notebook and writes their titles, linked to the anchor of
the example (e.g. book1-epubch2.xhtml#x10-73010r8), into the second column.
The PuLP link is used because the book links it reliably (one example links
the wrong Gurobi notebook). Rows without a match are left unchanged. Rerun
after the book is rebuilt: the anchors are generated and can change.
"""

import html
import re
import sys
from pathlib import Path

SITE = "https://open-optimization.github.io/open-optimization-or-book/html/"
README = Path(__file__).resolve().parent.parent / "README.md"
ROW = re.compile(r"^\| \[(\w+)\]\(models/\w+\) \| ([^|]*) \|", re.M)


def examples(pages: dict[str, str], model: str) -> list[str]:
    """Markdown links to all examples that link the model's PuLP notebook."""
    links = []
    for page, text in pages.items():
        for nb in {f"/{model}_pulp.ipynb", f"/{model.replace('_', '-')}-pulp.ipynb"}:
            for hit in re.finditer(re.escape(nb), text):
                anchor = list(re.finditer(r'<a id="([^"]+)"', text[:hit.start()]))[-1]
                heading = re.search(r'<p class="noindent">(.*?)</p>', text[anchor.end():hit.start()], re.S)
                title = " ".join(html.unescape(re.sub(r"<[^>]+>", "", heading.group(1))).split())
                title = re.sub(r"\(\s+", "(", title)  # MathML in titles leaves "( T = 10)"
                links.append(f"[{title}]({SITE}{page}#{anchor.group(1)})")
    return links


def main(upstream: Path) -> None:
    pages = {p.name: p.read_text() for p in sorted((upstream / "html").glob("book1-epub*.xhtml"))}
    readme = README.read_text()

    def replace(row: re.Match) -> str:
        links = examples(pages, row.group(1))
        if not links:
            print(f"{row.group(1)}: no example found, left unchanged")
            return row.group(0)
        return f"| [{row.group(1)}](models/{row.group(1)}) | {'<br>'.join(links)} |"

    README.write_text(ROW.sub(replace, readme))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
