#!/usr/bin/env python3
"""Deterministic post-patch overlay for locale JSON keys and authz-matrix MATRIX.md.

Eliminates recurring unified-diff tail conflicts across all 13 locale JSON files
and MATRIX.md route/surface counts whenever rebasing onto a new upstream Quackback tag.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys


def apply_locales(target: pathlib.Path, overlay_path: pathlib.Path) -> None:
    overlay = json.loads(overlay_path.read_text(encoding="utf-8"))
    locales_dir = target / "apps" / "web" / "src" / "locales"
    for filename, entries in sorted(overlay.items()):
        lf = locales_dir / filename
        if not lf.is_file():
            raise SystemExit(f"missing locale file: {lf}")
        data = json.loads(lf.read_text(encoding="utf-8"))
        for key, value in entries.items():
            data[key] = value
        lf.write_bytes((json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def insert_table_row(lines: list[str], start_idx: int, end_idx: int, row: str, sort_key_fn) -> tuple[list[str], bool]:
    """Insert a markdown table row in sorted order within [start_idx, end_idx) if absent."""
    if any(line == row for line in lines[start_idx:end_idx]):
        return lines, False
    row_key = sort_key_fn(row)
    insert_at = end_idx
    for i in range(start_idx, end_idx):
        if lines[i].startswith("| ") and not lines[i].startswith("| ---"):
            if sort_key_fn(lines[i]) > row_key:
                insert_at = i
                break
    return lines[:insert_at] + [row] + lines[insert_at:], True


def find_table_bounds(lines: list[str], heading_idx: int) -> tuple[int, int]:
    """Return [first_data_row, one_past_last_data_row) for the markdown table after heading_idx."""
    i = heading_idx + 1
    while i < len(lines) and not lines[i].startswith("| ---"):
        i += 1
    start = i + 1
    end = start
    while end < len(lines) and lines[end].startswith("| "):
        end += 1
    return start, end


def apply_matrix(target: pathlib.Path) -> None:
    matrix_path = target / "apps" / "web" / "src" / "lib" / "server" / "policy" / "authz-matrix" / "MATRIX.md"
    if not matrix_path.is_file():
        raise SystemExit(f"missing MATRIX.md: {matrix_path}")
    lines = matrix_path.read_text(encoding="utf-8").replace("\r\n", "\n").splitlines()

    def surface_key(row: str) -> str:
        return row.split("|")[1].strip().strip("`").lower()

    added_gated = 0
    added_ungated = 0

    # 1. Server functions (requireAuth)
    sf_idx = next(i for i, l in enumerate(lines) if l.startswith("### Server functions (`requireAuth`)"))
    s, e = find_table_bounds(lines, sf_idx)
    sf_row = "| `lib/server/functions/widget/native-host.ts`::nativeHostActionFn | END_USER (any authenticated) |"
    lines, inserted = insert_table_row(lines, s, e, sf_row, surface_key)
    if inserted:
        added_gated += 1
    s, e = find_table_bounds(lines, sf_idx)
    lines[sf_idx] = re.sub(r"— \d+ surfaces", f"— {e - s} surfaces", lines[sf_idx])

    # 2. Public REST API (withApiKeyAuth)
    api_idx = next(i for i, l in enumerate(lines) if l.startswith("### Public REST API (`withApiKeyAuth`)"))
    s, e = find_table_bounds(lines, api_idx)
    api_row = "| `routes/api/v1/suggestions/index.ts`::GET | suggestion.view |"
    lines, inserted = insert_table_row(lines, s, e, api_row, surface_key)
    if inserted:
        added_gated += 1
    s, e = find_table_bounds(lines, api_idx)
    lines[api_idx] = re.sub(r"— \d+ surfaces", f"— {e - s} surfaces", lines[api_idx])

    # 3. MCP tools
    mcp_idx = next(i for i, l in enumerate(lines) if l.endswith('tools. "Team" = requires an admin/member role in addition to the scope.'))
    s, e = find_table_bounds(lines, mcp_idx)
    mcp_row = "| list_suggestions | read:feedback | ✓ |"
    lines, _ = insert_table_row(lines, s, e, mcp_row, surface_key)
    s, e = find_table_bounds(lines, mcp_idx)
    lines[mcp_idx] = re.sub(r"^\d+ tools\.", f"{e - s} tools.", lines[mcp_idx])

    # 4. Entry points without a requireAuth/key gate
    ep_idx = next(i for i, l in enumerate(lines) if re.match(r"^\d+ of \d+ entry points hold no ", l))
    m = re.match(r"^(\d+) of (\d+) entry points hold no ", lines[ep_idx])
    assert m is not None
    prev_total = int(m.group(2))
    s, e = find_table_bounds(lines, ep_idx)
    for row in [
        "| `routes/[_]_ipc-assets.$filename.ts`::GET | route |",
        "| `routes/[_]_ipc-jobs.health.ts`::GET | route |",
    ]:
        lines, inserted = insert_table_row(lines, s, e, row, surface_key)
        if inserted:
            added_ungated += 1
            e += 1
    s, e = find_table_bounds(lines, ep_idx)
    new_ungated = e - s
    new_total = prev_total + added_gated + added_ungated
    lines[ep_idx] = re.sub(
        r"^\d+ of \d+ entry points hold no ",
        f"{new_ungated} of {new_total} entry points hold no ",
        lines[ep_idx],
    )

    matrix_path.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: post-apply.py <target-dir>")
    target = pathlib.Path(sys.argv[1]).resolve()
    here = pathlib.Path(__file__).resolve().parent
    apply_locales(target, here / "locales-overlay.json")
    apply_matrix(target)


if __name__ == "__main__":
    main()
