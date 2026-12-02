"""Check the ADQL blocks of the notes against the recorded DR4 data model.

For every ``sql``, ``postgresql`` or ``adql`` code block in ``docs/``, list the ``gaiadr4`` tables
that the data model does not describe and the identifiers that are neither ADQL words, aliases,
table names nor columns of the tables the block names. Quoted strings and comments are ignored.
A block without a ``gaiadr4`` table (a quoted WHERE clause) is checked against all columns' tables
only in the report, so its identifiers appear with the tables that hold them.

Needs ``records/dr4_datamodel_columns.csv`` (``scripts/fetch_dr4_datamodel_columns.py``).

Usage: ``uv run --locked python scripts/check_query_columns.py``
"""

import csv
import re
from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
COLUMNS_PATH = REPOSITORY_ROOT / "records" / "dr4_datamodel_columns.csv"
EXCLUDED_FILES = {"html_documentation_guide.md"}
ADQL_WORDS = {
    "select", "from", "where", "and", "or", "not", "as", "join", "inner", "left", "on", "using",
    "in", "is", "null", "distinct", "count", "abs", "mod", "power", "between", "union", "top",
    "contains", "point", "circle", "icrs", "distance", "ilike", "like", "true", "false", "order",
    "by", "group", "desc", "asc", "gaiadr4", "with", "if_then_else", "to_boolean", "to_double",
    "coalesce", "cos", "radians", "case", "when", "then", "else", "end", "sqrt", "log10",
    "exists", "having",
}  # fmt: skip


def load_columns() -> dict[str, set[str]]:
    lines = [line for line in COLUMNS_PATH.open() if not line.startswith("#")]
    columns_by_table: dict[str, set[str]] = {}
    for row in csv.DictReader(lines):
        columns_by_table.setdefault(row["table_name"], set()).add(row["column_name"].lower())
    return columns_by_table


def check_block(block: str, columns_by_table: dict[str, set[str]]) -> tuple[list[str], list[str]]:
    block = re.sub(r"'[^']*'", "", block)
    block = re.sub(r"--[^\n]*", "", block)
    tables = {name.lower() for name in re.findall(r"gaiadr4\.([a-z0-9_]+)", block, re.I)}
    aliases = {name.lower() for name in re.findall(r"\bas\s+([a-z_][a-z0-9_]*)", block, re.I)}
    aliases |= {
        name.lower()
        for name in re.findall(r"gaiadr4\.[a-z0-9_]+\s+(?:as\s+)?([a-z_][a-z0-9_]*)", block, re.I)
    }
    identifiers = set(re.findall(r"\b[a-z_][a-z0-9_]*\b", block.lower()))
    unknown_tables = sorted(table for table in tables if table not in columns_by_table)
    allowed = ADQL_WORDS | aliases | tables
    allowed |= set().union(*(columns_by_table.get(table, set()) for table in tables))
    unknown_identifiers = sorted(identifiers - allowed)
    return unknown_tables, unknown_identifiers


def main() -> None:
    columns_by_table = load_columns()
    for path in sorted((REPOSITORY_ROOT / "docs").rglob("*.md")):
        if {"_build", "_static"} & set(path.parts) or path.name in EXCLUDED_FILES:
            continue
        text = path.read_text()
        for match in re.finditer(r"```(?:sql|postgresql|adql)\n(.*?)```", text, re.S):
            unknown_tables, unknown_identifiers = check_block(match.group(1), columns_by_table)
            if not unknown_tables and not unknown_identifiers:
                continue
            line = text[: match.start()].count("\n") + 1
            print(f"{path.relative_to(REPOSITORY_ROOT)}:{line} unknown tables: {unknown_tables}")
            for identifier in unknown_identifiers:
                holders = sorted(t for t, c in columns_by_table.items() if identifier in c)[:3]
                print(f"    {identifier}: in {holders or 'no table'}")


if __name__ == "__main__":
    main()
