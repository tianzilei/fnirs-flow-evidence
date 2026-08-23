#!/usr/bin/env python3
"""Build the public fnirs-flow v1.2.4 evidence source-data archive."""

from __future__ import annotations

import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "release_assets/fnirs-flow-v1.2.4-evidence-source-data-20260823.zip"
PREFIX = "fnirs-flow-v1.2.4-evidence-source-data-20260823"
INPUTS = (
    (ROOT / "runtime_snapshot/v1.2.4", "runtime_snapshot"),
    (ROOT / "execution_evidence/v1.2.4/source_data", "source_data"),
)


def main() -> int:
    members: list[tuple[Path, str]] = []
    for source_root, archive_root in INPUTS:
        for path in sorted(item for item in source_root.rglob("*") if item.is_file()):
            relative = path.relative_to(source_root).as_posix()
            members.append((path, f"{PREFIX}/{archive_root}/{relative}"))

    temporary = OUTPUT.with_suffix(".zip.tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as bundle:
        for path, archive_name in members:
            bundle.write(path, archive_name)
    temporary.replace(OUTPUT)
    print(f"Wrote {OUTPUT}")
    print(f"Members: {len(members)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
