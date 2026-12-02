"""Record the Gaia DR4 archive table list from the official DR4 content page.

Writes two CSV files to ``records/``: the main table list (row counts and volumes) and the
supplementary list of performance-verification and supplementary NSS tables.

Usage: ``uv run --locked python scripts/fetch_dr4_table_list.py``
"""

import csv
import datetime
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

SOURCE_URL = "https://www.cosmos.esa.int/web/gaia/dr4"
RECORDS_DIRECTORY = Path(__file__).resolve().parent.parent / "records"
MAIN_TABLE_HEADER = [
    "id",
    "section",
    "table_name",
    "description",
    "category",
    "new_in_dr4",
    "data_level",
    "label",
    "access",
    "rows",
    "volume",
]
SUPPLEMENTARY_TABLE_HEADER = ["section", "table_name", "description", "access", "comments"]


class TableCollector(HTMLParser):
    """Collect the text of every cell of every HTML table, row by row."""

    def __init__(self) -> None:
        super().__init__()
        self.tables: list[list[list[str]]] = []
        self.current_row: list[str] | None = None
        self.current_cell: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "table":
            self.tables.append([])
        elif tag == "tr" and self.tables:
            self.current_row = []
        elif tag in ("td", "th") and self.current_row is not None:
            self.current_cell = []

    def handle_endtag(self, tag: str) -> None:
        if tag in ("td", "th") and self.current_cell is not None and self.current_row is not None:
            text = " ".join("".join(self.current_cell).replace("​", "").split())
            self.current_row.append(text)
            self.current_cell = None
        elif tag == "tr" and self.current_row is not None:
            if self.current_row:
                self.tables[-1].append(self.current_row)
            self.current_row = None

    def handle_data(self, data: str) -> None:
        if self.current_cell is not None:
            self.current_cell.append(data)


def write_table(path: Path, header: list[str], rows: list[list[str]], retrieved: str) -> None:
    with path.open("w", newline="") as file:
        file.write(f"# Source: {SOURCE_URL} (retrieved {retrieved})\n")
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def main() -> None:
    request = urllib.request.Request(SOURCE_URL, headers={"User-Agent": "gaia-fun-records/0.1"})
    with urllib.request.urlopen(request, timeout=60) as response:
        page = response.read().decode("utf-8")
    collector = TableCollector()
    collector.feed(page)
    main_table, supplementary_table = collector.tables[0], collector.tables[1]
    main_rows = [row for row in main_table[1:] if len(row) == len(MAIN_TABLE_HEADER)]
    for row in main_rows:
        row[9] = row[9].replace(",", "")
    supplementary_rows = [
        row for row in supplementary_table[1:] if len(row) == len(SUPPLEMENTARY_TABLE_HEADER)
    ]
    retrieved = datetime.date.today().isoformat()
    RECORDS_DIRECTORY.mkdir(exist_ok=True)
    write_table(
        RECORDS_DIRECTORY / "dr4_archive_tables.csv", MAIN_TABLE_HEADER, main_rows, retrieved
    )
    write_table(
        RECORDS_DIRECTORY / "dr4_supplementary_tables.csv",
        SUPPLEMENTARY_TABLE_HEADER,
        supplementary_rows,
        retrieved,
    )
    print(f"{len(main_rows)} main tables, {len(supplementary_rows)} supplementary tables")


if __name__ == "__main__":
    main()
