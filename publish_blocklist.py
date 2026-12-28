#!/usr/bin/env python3
"""Fetch pinned public sources and produce a verified ADBL v2 blocklist."""

import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import urllib.request
import zlib

SOURCES = (
    ("hagezi/dns-blocklists", "main", "wildcard/pro.plus-onlydomains.txt"),
    ("StevenBlack/hosts", "master", "hosts"),
    ("bigdargon/hostsVN", "master", "hosts"),
)


def pinned_source(repo, branch, path):
    headers = {"Accept": "application/vnd.github+json"}
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/commits/{branch}", headers=headers
    )
    with urllib.request.urlopen(request, timeout=30) as resp:
        commit = json.load(resp)["sha"]
    return f"https://raw.githubusercontent.com/{repo}/{commit}/{path}"


def validate(blob):
    magic, version, hash_bits, prefix_bits, _, entries, checksum = struct.unpack_from(
        "<4sBBBBII", blob
    )
    payload = blob[32:]
    if (
        (magic, version, hash_bits, prefix_bits) != (b"ADBL", 2, 48, 16)
        or not 200_000 <= entries <= 900_000
        or len(payload) != 4 * ((1 << prefix_bits) + 1 + entries)
        or zlib.crc32(payload) != checksum
    ):
        raise ValueError("Invalid ADBL v2 blocklist")
    return entries


def main():
    root = Path(__file__).resolve().parent
    target = root / "blocklist.bin"
    next_file = root / "blocklist.next"
    urls = [pinned_source(*source) for source in SOURCES]
    command = [sys.executable, str(root / "build_blocklist.py")]
    if target.exists():
        command.extend(["--previous", str(target)])
    subprocess.run([*command, str(next_file), *urls], check=True)

    blob = next_file.read_bytes()
    print(f"Verified {validate(blob):,} entries.")
    if not target.exists() or blob[32:] != target.read_bytes()[32:]:
        next_file.replace(target)
        (root / "blocklist-sources.txt").write_text("\n".join(urls) + "\n", encoding="utf-8")
    next_file.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
