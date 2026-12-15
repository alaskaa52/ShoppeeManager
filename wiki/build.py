"""Build the single-file wiki reader from the curated Markdown index."""

from base64 import b64encode
from html import escape
from pathlib import Path
import re

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / "FDEM Wiki.html"
PRACTICE_LABEL = ROOT.parent / "output" / "pdf" / "FDEM-Practice-T42.pdf"
INTERACTIVE_PAGES = {
    "partner-price": "calculator.html",
    "owner-products": "products.html",
    "owner-collection": "collection.html",
}
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")


def page_id(path: Path) -> str:
    return path.relative_to(ROOT).with_suffix("").as_posix().replace("/", "-")


def navigation(index: Path) -> tuple[str, dict[Path, str]]:
    pages = {index: "Home"}
    links = ['<a href="#index">Overview</a>']
    section = ""
    for line in index.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:]
            links.append(f"<h2>{escape(section)}</h2>")
        elif line.startswith("- "):
            match = re.match(r"^- \[([^\]]+)\]\(([^)]+\.md)\)", line)
            if not match or not section:
                raise ValueError(f"Expected a page link under a heading: {line}")
            label, name = match.groups()
            path = (ROOT / name).resolve()
            if path in pages or not path.is_relative_to(ROOT) or not path.is_file():
                raise ValueError(f"Invalid or duplicate index entry: {name}")
            pages[path] = section
            links.append(f'<a href="#{page_id(path)}">{escape(label)}</a>')

    missing = set(ROOT.rglob("*.md")) - pages.keys()
    if missing:
        raise ValueError(f"Unindexed pages: {missing}")
    if len(set(map(page_id, pages))) != len(pages):
        raise ValueError("Two pages have the same reader ID")
    return "\n".join(links), pages


def render_page(path: Path, pages: dict[Path, str]) -> str:
    tokens = MARKDOWN.parse(path.read_text(encoding="utf-8"))
    titles = [t for t in tokens if t.type == "heading_open" and t.tag == "h1"]
    if len(titles) != 1:
        raise ValueError(f"Expected one page title: {path}")
    for token in tokens:
        for child in token.children or []:
            if child.type != "link_open":
                continue
            href = child.attrs["href"]
            if href.startswith("https://"):
                child.attrSet("target", "_blank")
                child.attrSet("rel", "noopener noreferrer")
            else:
                target = (path.parent / href).resolve()
                if target == PRACTICE_LABEL:
                    encoded = b64encode(PRACTICE_LABEL.read_bytes()).decode("ascii")
                    child.attrSet("href", "data:application/pdf;base64," + encoded)
                    child.attrSet("download", PRACTICE_LABEL.name)
                    continue
                if target not in pages:
                    raise ValueError(f"Broken link in {path.name}: {href}")
                child.attrSet("href", "#" + page_id(target))

    body = MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})
    if page_id(path) in INTERACTIVE_PAGES:
        example = (ROOT / INTERACTIVE_PAGES[page_id(path)]).read_text(encoding="utf-8")
        example_start = body.index("<h2>")
        body = body[:example_start] + example + body[example_start:]
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    hidden = "" if page_id(path) == "index" else " hidden"
    return f'<article id="{page_id(path)}" data-group="{escape(pages[path])}"{hidden}>\n{body}</article>'


def main() -> None:
    nav, pages = navigation(ROOT / "index.md")
    articles = "\n".join(render_page(path, pages) for path in pages)
    template = (ROOT / "reader.html").read_text(encoding="utf-8")
    result = template.replace("<!--NAV-->", nav).replace("<!--PAGES-->", articles)
    OUTPUT.write_text(result, encoding="utf-8")
    print(f"Built {OUTPUT.name} with {len(pages)} pages. All local links resolved.")


if __name__ == "__main__":
    main()
