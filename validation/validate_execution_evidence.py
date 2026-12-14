#!/usr/bin/env python3
"""Check the v1.3.3 execution evidence against the public archive index."""

import csv
import gzip
import subprocess
import sys
from hashlib import sha256
from io import BytesIO
from pathlib import Path, PurePosixPath
import re
from zipfile import ZipFile

from validate_evidence import PRIVATE_PATH_PATTERNS

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "execution_evidence" / "v1.3.3"
FORBIDDEN_SUFFIXES = {".doc", ".docx", ".docm", ".snirf", ".nirs", ".xlsx", ".html", ".pdf", ".sqlite3", ".env", ".pem"}
TEXT_SUFFIXES = {".csv", ".cjs", ".json", ".jsonl", ".md", ".py", ".txt", ".xml", ".yaml", ".yml", ".tsv", ".cfg", ".verify", ".r", ".drawio"}
CREDENTIAL = re.compile(
    rb"(?:nvapi-[a-z0-9._-]{22,}|sk-sp-[a-z0-9._-]{22,}|github_pat_[a-z0-9_]{25,}|"
    rb"ark-(?:[0-9a-f]{8}-)(?:[0-9a-f]{4}-){3}[0-9a-f]{12}|"
    rb"gh[pousr]_[a-z0-9_]{25,}|-----BEGIN (?:OPENSSH|RSA|EC|DSA) PRIVATE KEY-----)",
    re.IGNORECASE,
)


def check_entry(name: str, data: bytes) -> None:
    suffix = PurePosixPath(name).suffix.lower()
    if suffix in FORBIDDEN_SUFFIXES:
        raise ValueError(f"Excluded evidence file: {name}")
    if suffix in {".zip", ".npz"}:
        with ZipFile(BytesIO(data)) as archive:
            seen = set()
            for item in archive.infolist():
                path = PurePosixPath(item.filename)
                if (path.is_absolute() or ".." in path.parts or "\\" in item.filename
                        or item.filename in seen or re.match(r"^[A-Za-z]:", item.filename)
                        or (item.external_attr >> 16) & 0o170000 == 0o120000):
                    raise ValueError(f"Unsafe member: {name}/{item.filename}")
                seen.add(item.filename)
                check_entry(f"{name}/{item.filename}", archive.read(item))
    elif suffix == ".gz":
        check_entry(name[:-3], gzip.decompress(data))
    elif suffix in TEXT_SUFFIXES:
        text = data.decode("utf-8-sig")
        if CREDENTIAL.search(data) or any(pattern.search(text) for pattern in PRIVATE_PATH_PATTERNS):
            raise ValueError(f"{name}: possible local path or credential")
        if re.search(r"(?i)(?:\bbearer\s+[\w.-]{20,}|\bsk-[\w-]{20,}|"
                     r'["\x27](?:api_key|access_token|password)["\x27]\s*:\s*["\x27][^"\x27]+)', text):
            raise ValueError(f"{name}: possible credential")


def validate() -> None:
    snapshots = {p.name for p in EVIDENCE.parent.iterdir() if p.is_dir()}
    if snapshots != {EVIDENCE.name}:
        raise ValueError(f"Unexpected execution directories: {snapshots}")
    manifest = {}
    for line in (EVIDENCE / "SHA256SUMS").read_text().splitlines():
        checksum, filename = line.split("  ", 1)
        if filename in manifest or not re.fullmatch("[a-f0-9]{64}", checksum):
            raise ValueError(f"Invalid checksum entry: {filename}")
        manifest[filename] = checksum
    files = {p.relative_to(EVIDENCE).as_posix() for p in EVIDENCE.rglob("*")
             if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"
             and not p.name.startswith("._") and p != EVIDENCE / "SHA256SUMS"}
    if set(manifest) != files:
        raise ValueError(f"Inventory mismatch: {sorted(set(manifest) ^ files)}")
    for name, checksum in manifest.items():
        path = EVIDENCE / name
        data = path.read_bytes()
        if not path.resolve().is_relative_to(EVIDENCE) or sha256(data).hexdigest() != checksum:
            raise ValueError(f"Invalid file or checksum: {name}")
        check_entry(name, data)
    with ZipFile(EVIDENCE / "figures.zip") as archive:
        plates = {f"plates/Figure_{k}.png" for k in (*range(1, 9), "S1", "S2", "S3", "S4")}
        if {n for n in archive.namelist() if n.startswith("plates/")} != plates:
            raise ValueError("Incomplete figure set")
        sources = list(csv.DictReader(archive.read("process_data/inputs.csv").decode().splitlines()))
        if len(sources) != 45:
            raise ValueError("Unexpected figure input count")
        for r in sources:
            key = r["project_relative_source"]
            if manifest.get(key) != r["sha256"]:
                raise ValueError(f"Figure input does not match the archived file: {key}")
    for doc in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8-sig")):
            if link.startswith(("https://", "http://", "#", "mailto:")):
                continue
            target = (doc.parent / link.split("#")[0]).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                raise ValueError(f"Missing local link in {doc.name}: {link}")
    subprocess.run([sys.executable, "-B", EVIDENCE / "scripts/verify.py"], check=True)
    print(f"Execution evidence validation: PASS ({len(files)} files, 12 figures, 45 figure inputs)")


if __name__ == "__main__":
    validate()
