"""Record every table column described in the Gaia DR4 data model (documentation Chapter 25).

Crawls the chapter's section pages and their table pages, and writes one row per column to
``records/dr4_datamodel_columns.csv``: section, table, column, short description, type and unit.
A column entry is recognised by its anchor ``<table>-<column>``.

Usage: ``uv run --locked python scripts/fetch_dr4_datamodel_columns.py``
"""

import csv
import datetime
import re
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

CHAPTER_URL = "https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/"
OUTPUT_PATH = Path(__file__).resolve().parent.parent / "records" / "dr4_datamodel_columns.csv"
HEADER = ["section", "table_name", "column_name", "description", "type_and_unit", "page"]
REQUEST_PAUSE_SECONDS = 0.5
TYPE_PATTERN = re.compile(r"^(?P<description>.*?)\s*\((?P<type_and_unit>[^()]*)\)\s*$")


class ColumnCollector(HTMLParser):
    """Collect hrefs, and the text that follows each ``<table>-<column>`` anchor in a paragraph."""

    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []
        self.entries: list[tuple[str, str]] = []
        self.current_anchor: str | None = None
        self.current_text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "a" and attributes.get("href"):
            self.hrefs.append(attributes["href"] or "")
        if tag == "a" and attributes.get("class") == "ltx_anchor" and attributes.get("id"):
            self.current_anchor = attributes["id"]
            self.current_text = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "p" and self.current_anchor is not None:
            self.entries.append((self.current_anchor, " ".join("".join(self.current_text).split())))
            self.current_anchor = None

    def handle_data(self, data: str) -> None:
        if self.current_anchor is not None:
            self.current_text.append(data)


def fetch(url: str) -> ColumnCollector:
    time.sleep(REQUEST_PAUSE_SECONDS)
    request = urllib.request.Request(url, headers={"User-Agent": "gaia-fun-records/0.1"})
    with urllib.request.urlopen(request, timeout=60) as response:
        page = response.read().decode("utf-8")
    collector = ColumnCollector()
    collector.feed(page)
    return collector


def child_links(base_url: str, hrefs: list[str], pattern: str) -> list[str]:
    links = []
    for href in hrefs:
        if re.fullmatch(pattern, href.split("#")[0]):
            absolute = urllib.parse.urljoin(base_url, href.split("#")[0])
            if absolute not in links:
                links.append(absolute)
    return links


def parse_entry(table_name: str, anchor: str, text: str) -> tuple[str, str, str] | None:
    if not anchor.startswith(f"{table_name}-"):
        return None
    column_name = anchor[len(table_name) + 1 :]
    _, _, after_name = text.partition(":")
    match = TYPE_PATTERN.match(after_name.strip())
    if match is None:
        return column_name, after_name.strip(), ""
    return column_name, match["description"], match["type_and_unit"]


def main() -> None:
    chapter = fetch(CHAPTER_URL)
    section_urls = child_links(CHAPTER_URL, chapter.hrefs, r"sec_dm_[a-z0-9_\-]+/")
    rows = []
    for section_url in section_urls:
        section = fetch(section_url)
        section_name = section_url.rstrip("/").rsplit("/", 1)[-1]
        table_urls = child_links(section_url, section.hrefs, r"ssec_dm_[a-z0-9_]+\.html")
        for table_url in table_urls:
            table_name = table_url.rsplit("/", 1)[-1].removeprefix("ssec_dm_").removesuffix(".html")
            table_page = fetch(table_url)
            for anchor, text in table_page.entries:
                parsed = parse_entry(table_name, anchor, text)
                if parsed is not None:
                    rows.append([section_name, table_name, *parsed, table_url])
    retrieved = datetime.date.today().isoformat()
    with OUTPUT_PATH.open("w", newline="") as file:
        file.write(f"# Source: {CHAPTER_URL} (retrieved {retrieved})\n")
        writer = csv.writer(file)
        writer.writerow(HEADER)
        writer.writerows(rows)
    table_count = len({row[1] for row in rows})
    print(f"{len(rows)} columns in {table_count} tables from {len(section_urls)} sections")


if __name__ == "__main__":
    main()
