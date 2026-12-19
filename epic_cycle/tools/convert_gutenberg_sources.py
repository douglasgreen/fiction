#!/usr/bin/env python3
"""Convert Project Gutenberg HTML sources to clean Markdown for the Epic Cycle project.

- Keeps only content between the START and END Project Gutenberg markers.
- Removes PG credits/promotions, transcriber notes, PG editor notes, images/figure markup,
  page/line-number artifacts, CSS/scripts, and presentational wrappers.
- Converts verse (<pre>, stanzas, verse-line divs) to Markdown-friendly line-broken paragraphs.
- Converts tables to readable bullet lists.
- Renders with Pandoc to GitHub-Flavored Markdown.
"""
from __future__ import annotations

import html as htmlmod
import re
import subprocess
from pathlib import Path

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "sources"
OUT = ROOT / "markdown"

FILENAME_MAP = {
    "Hecuba and other plays by Euripides.htm": "hecuba-and-other-plays.md",
    "Hesiod, The Homeric Hymns, and Homerica, by Homer and Hesiod.htm": "hesiod-homeric-hymns-and-homerica.md",
    "The Aeneid by Virgil.htm": "the-aeneid.md",
    "The Electra of Euripides by Euripides.htm": "the-electra-of-euripides.md",
    "The Fall of Troy by Smyrnaeus Quintus.htm": "the-fall-of-troy.md",
    "The House of Atreus by Aeschylus.htm": "the-house-of-atreus.md",
    "The Iliad by Homer.htm": "the-iliad.md",
    "The Iphigenia in Tauris of Euripides by Euripides.htm": "the-iphigenia-in-tauris.md",
    "The Odyssey by Homer.htm": "the-odyssey.md",
    "The Rhesus of Euripides by Euripides.htm": "the-rhesus-of-euripides.md",
    "The Seven Plays by Sophocles.htm": "the-seven-plays-of-sophocles.md",
    "The Tragedies of Euripides, Volume I.htm": "the-tragedies-of-euripides-volume-i.md",
    "The Trojan Women of Euripides by Gilbert Murray.htm": "the-trojan-women.md",
    "Two Tragedies of Seneca-Medea and The Daughters of Troy by Lucius Annaeus Seneca.htm": "two-tragedies-of-seneca.md",
}

START_RE = re.compile(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", re.S | re.I)
END_RE = re.compile(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", re.S | re.I)
REMOVE_CLASSES = {"pagenum", "page2", "dpgn", "linenum", "pg-boilerplate", "pgheader"}
BLOCK = {
    "address", "article", "aside", "blockquote", "div", "dl", "fieldset",
    "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4",
    "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre",
    "section", "table", "ul",
}


def norm(s: str) -> str:
    return " ".join(s.split())


def html_collapse(s: str) -> str:
    """Collapse whitespace outside HTML tags in a fragment string."""
    parts = re.split(r"(<[^>]+>)", s)
    for i, p in enumerate(parts):
        if not p.startswith("<"):
            parts[i] = re.sub(r"\s+", " ", p.replace("\u00a0", " "))
    return "".join(parts).strip()


def extract_body(raw: str) -> str:
    sm = START_RE.search(raw)
    em = END_RE.search(raw)
    if not sm or not em:
        raise ValueError("Missing Project Gutenberg START/END marker")
    return raw[sm.end():em.start()]


def remove_pg_boilerplate(soup: BeautifulSoup) -> None:
    for c in soup.find_all(string=lambda t: isinstance(t, Comment)):
        c.extract()

    credit_re = re.compile(
        r"^\s*(Produced by|This eBook was produced by|E-text prepared by|Transcribed by|Credits\b|"
        r"Distributed Proofreading Team|Online Distributed Proofreading|Proofreading Team|"
        r"https?://\S*pgdp)",
        re.I,
    )
    changed = True
    while changed:
        changed = False
        for node in list(soup.contents):
            if isinstance(node, NavigableString):
                t = str(node).strip()
                if not t:
                    node.extract()
                    changed = True
                    break
                if credit_re.match(t):
                    node.extract()
                    changed = True
                    break
                break
            if isinstance(node, Tag):
                t = norm(node.get_text(" ", strip=True))
                if not t and node.name not in ("hr", "br", "table", "img", "figure"):
                    node.decompose()
                    changed = True
                    break
                if credit_re.match(t):
                    node.decompose()
                    changed = True
                    break
                if "several editions of this ebook in the Project Gutenberg collection" in t or (
                    "Project Gutenberg" in t and "editions" in t.lower() and node.name in ("div", "p")
                ):
                    nxt = node.find_next_sibling()
                    node.decompose()
                    if nxt is not None and nxt.name == "table":
                        nxt.decompose()
                    changed = True
                    break
                break
            break

    for el in list(soup.find_all(["p", "div"])):
        if el.parent is None:
            continue
        if re.match(r"^Project Gutenberg Editor['’]?s Note", norm(el.get_text(" ", strip=True)), re.I):
            el.decompose()

    for el in list(soup.find_all(["pre", "p", "div"])):
        if el.parent is None:
            continue
        if re.match(r"^End of (the )?Project Gutenberg", norm(el.get_text(" ", strip=True)), re.I):
            el.decompose()

    for h in list(soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])):
        if h.parent is None:
            continue
        if "transcriber" in norm(h.get_text()).lower():
            nxt = h.find_next_sibling()
            h.decompose()
            while nxt is not None and not (isinstance(nxt, Tag) and nxt.name in ("h1", "h2", "h3", "h4", "h5", "h6")):
                nxt2 = nxt.find_next_sibling()
                if isinstance(nxt, Tag):
                    nxt.decompose()
                else:
                    nxt.extract()
                nxt = nxt2

    for el in list(soup.find_all(["p", "div", "section"])):
        if el.parent is None:
            continue
        if re.match(r"^Transcriber['’]?s? notes?", norm(el.get_text(" ", strip=True)), re.I):
            el.decompose()

    for tag in soup.find_all(
        ["script", "style", "noscript", "link", "meta", "img", "picture", "svg", "figure", "iframe", "video", "audio", "canvas"]
    ):
        tag.decompose()

    for tag in list(soup.find_all(class_=lambda c: c and any(x in REMOVE_CLASSES for x in (c if isinstance(c, list) else c.split())))):
        if tag.parent is not None:
            tag.decompose()

    for tag in list(soup.find_all(["footer", "section"])):
        cls = tag.get("class") or []
        if "pg-boilerplate" in cls or "pgheader" in cls:
            tag.decompose()


def pre_to_paragraphs(soup: BeautifulSoup) -> None:
    """Convert <pre> blocks (used for verse in some sources) to <p> with <br/> lines."""
    for pre in list(soup.find_all("pre")):
        lines: list[list[str]] = [[]]
        stack: list[tuple[str, str]] = []

        def emit(s: str) -> None:
            lines[-1].append(s)

        def newline() -> None:
            closing = "".join(f"</{name}>" for name, _ in reversed(stack))
            opening = "".join(f"<{name}{attrs}>" for name, attrs in stack)
            emit(closing)
            lines.append([])
            if opening:
                emit(opening)

        def walk(node) -> None:
            if isinstance(node, NavigableString):
                parts = str(node).split("\n")
                for i, part in enumerate(parts):
                    if i > 0:
                        newline()
                    if part:
                        emit(htmlmod.escape(part, quote=False))
            elif isinstance(node, Tag):
                if node.name == "br":
                    newline()
                elif node.name in ("i", "em", "b", "strong", "sup", "sub"):
                    stack.append((node.name, ""))
                    emit(f"<{node.name}>")
                    for ch in node.children:
                        walk(ch)
                    stack.pop()
                    emit(f"</{node.name}>")
                else:
                    for ch in node.children:
                        walk(ch)

        for ch in pre.children:
            walk(ch)
        cleaned = [html_collapse("".join(l)) for l in lines]
        paras: list[list[str]] = []
        cur: list[str] = []
        for line in cleaned:
            if re.sub(r"<[^>]+>", "", line).strip() == "":
                if cur:
                    paras.append(cur)
                    cur = []
            else:
                cur.append(line)
        if cur:
            paras.append(cur)
        new_ps = []
        for group in paras:
            p = soup.new_tag("p")
            frag = BeautifulSoup("<br/>\n".join(group), "html.parser")
            for c in list(frag.contents):
                p.append(c.extract())
            new_ps.append(p)
        for p in new_ps:
            pre.insert_before(p)
        pre.decompose()


def flatten_stanzas(soup: BeautifulSoup) -> None:
    for st in list(soup.find_all("div", class_="stanza")):
        block_children = [c for c in st.children if isinstance(c, Tag) and c.name in BLOCK]
        if block_children:
            lines = []
            for c in st.children:
                if isinstance(c, NavigableString):
                    t = norm(str(c))
                    if t:
                        lines.append(htmlmod.escape(t))
                elif isinstance(c, Tag):
                    if c.name in BLOCK:
                        inner = html_collapse(c.decode_contents())
                    else:
                        inner = html_collapse(str(c))
                    if inner:
                        lines.append(inner)
            content = "<br/>\n".join(lines)
        else:
            content = st.decode_contents().strip()
        newp = soup.new_tag("p")
        frag = BeautifulSoup(content or "", "html.parser")
        for c in list(frag.contents):
            newp.append(c.extract())
        st.replace_with(newp)

    for div in list(soup.find_all("div")):
        cls = div.get("class") or []
        if any(c.startswith("indent") or c in ("verse", "center", "right", "center2") for c in cls):
            newp = soup.new_tag("p")
            for c in list(div.contents):
                newp.append(c.extract())
            div.replace_with(newp)


def tables_to_lists(soup: BeautifulSoup) -> None:
    for tbl in list(soup.find_all("table")):
        ul = soup.new_tag("ul")
        for tr in tbl.find_all("tr"):
            cells = tr.find_all(["td", "th"], recursive=False)
            if not cells:
                continue
            pieces = []
            for cell in cells:
                for br in cell.find_all("br"):
                    br.replace_with(" ")
                plain = norm(cell.get_text(" ", strip=True))
                if plain in ("", "}", "{"):
                    continue
                inner = html_collapse(cell.decode_contents())
                if inner:
                    pieces.append(inner)
            if not pieces:
                continue
            li = soup.new_tag("li")
            frag = BeautifulSoup(" — ".join(pieces), "html.parser")
            for c in list(frag.contents):
                li.append(c.extract())
            ul.append(li)
        if ul.find("li"):
            tbl.replace_with(ul)
        else:
            tbl.decompose()


def normalize_text_nodes(soup: BeautifulSoup) -> None:
    for s in list(soup.find_all(string=True)):
        if isinstance(s, Comment):
            s.extract()
            continue
        t = str(s).replace("\u00a0", " ")
        t = re.sub(r"\s+", " ", t)
        if t.strip() == ">":
            t = ""
        if t != str(s):
            s.replace_with(t)


def cleanup_dom(soup: BeautifulSoup) -> None:
    def effectively_empty(el: Tag) -> bool:
        if el.name in ("br", "hr", "td", "th", "tr", "table", "tbody", "thead", "ul", "ol"):
            return False
        if el.get_text("", strip=True):
            return False
        if el.find(["img", "table", "hr"]) is not None:
            return False
        return True

    for _ in range(5):
        removed = False
        for el in list(soup.find_all(True)):
            if el.parent is None:
                continue
            if effectively_empty(el):
                el.decompose()
                removed = True
        for tr in list(soup.find_all("tr")):
            if not tr.find(["td", "th"]):
                tr.decompose()
                removed = True
        for li in list(soup.find_all("li")):
            if not li.get_text(strip=True):
                li.decompose()
                removed = True
        if not removed:
            break


def transform_html(path: Path) -> str:
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    body = extract_body(raw)
    soup = BeautifulSoup(body, "html.parser")
    remove_pg_boilerplate(soup)
    pre_to_paragraphs(soup)
    flatten_stanzas(soup)
    tables_to_lists(soup)
    for tag in list(soup.find_all(["span", "a", "big", "small", "font", "center", "section", "article", "header", "main", "tt", "u", "ins"])):
        if tag.parent is not None:
            tag.unwrap()
    normalize_text_nodes(soup)
    cleanup_dom(soup)
    for div in list(soup.find_all("div")):
        if div.parent is not None:
            div.unwrap()
    normalize_text_nodes(soup)
    cleanup_dom(soup)
    for tag in soup.find_all(True):
        tag.attrs = {}
    for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
        for br in h.find_all("br"):
            br.replace_with(" ")
        txt = norm(h.get_text(" "))
        if txt:
            h.clear()
            h.append(txt)
    cleanup_dom(soup)
    return str(soup)


def convert_file(src_path: Path, out_name: str) -> None:
    cleaned_html = transform_html(src_path)
    proc = subprocess.run(
        ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none"],
        input=cleaned_html,
        text=True,
        capture_output=True,
        check=True,
    )
    md = proc.stdout.replace("\u00a0", " ")
    md = "\n".join("" if not line.strip() else line for line in md.split("\n"))
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    (OUT / out_name).write_text(md, encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    missing = [name for name in FILENAME_MAP if not (SRC / name).exists()]
    if missing:
        raise SystemExit(f"Missing source files: {missing}")
    for src_name, out_name in FILENAME_MAP.items():
        convert_file(SRC / src_name, out_name)
        print(f"{src_name} -> markdown/{out_name}")


if __name__ == "__main__":
    main()
