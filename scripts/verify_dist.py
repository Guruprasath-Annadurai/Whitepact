"""Check built packages before they are uploaded to PyPI.

Usage: python scripts/verify_dist.py dist/*

Fails (exit 1) when a source archive or wheel holds any file outside the
allowed paths, or any file whose name looks like an internal document.
Prints a SHA-256 manifest of the checked files on success.
"""

from __future__ import annotations

import hashlib
import re
import sys
import tarfile
import zipfile
from pathlib import Path

# Top-level paths a source archive may contain (mirrors the hatch sdist include list).
SDIST_ALLOWED = (
    "src/",
    "migrations/",
    "alembic.ini",
    "sdk/python/",
    "scripts/verify_dist.py",
    "tests/",
    "LICENSE",
    "README.md",
    "CHANGELOG.md",
    "SECURITY.md",
    "pyproject.toml",
    "PKG-INFO",
    ".gitignore",
)
# Top-level packages a wheel may contain.
WHEEL_ALLOWED = ("biasbuster/", "privacylabel/", "responsibleai/", "whitepact/")
# Document names that must never ship (checked on every non-code file).
RESTRICTED_DOC = re.compile(
    r"(founder|strateg|roadmap|pitch|outreach|investor|pricing|terms_of_service|"
    r"privacy_policy|^sla\.|dpa_|oem_|insurance|sales_|scope_of_work|internal_)",
    re.IGNORECASE,
)
# File types that must never ship, wherever they appear.
RESTRICTED_TYPE = re.compile(r"(^\.env($|\.)|\.pem$|\.key$|\.xlsx$|\.docx?$|\.pdf$)", re.IGNORECASE)
CODE_SUFFIXES = {".py", ".pyi", ".js", ".ts", ".css", ".html", ".json", ".ini", ".typed", ".mako"}


def _sdist_names(path: Path) -> list[str]:
    with tarfile.open(path) as tar:
        out = []
        for member in tar.getmembers():
            if member.isdir():
                continue
            parts = member.name.split("/", 1)
            out.append(parts[1] if len(parts) == 2 else parts[0])
        return out


def _wheel_names(path: Path) -> list[str]:
    with zipfile.ZipFile(path) as whl:
        return [n for n in whl.namelist() if not n.endswith("/") and ".dist-info/" not in n]


def check(path: Path) -> list[str]:
    if path.name.endswith(".tar.gz"):
        names, allowed = _sdist_names(path), SDIST_ALLOWED
    elif path.suffix == ".whl":
        names, allowed = _wheel_names(path), WHEEL_ALLOWED
    else:
        return [f"{path.name}: not a source archive or wheel"]
    problems = []
    for name in names:
        if not name.startswith(allowed):
            problems.append(f"{path.name}: {name} is outside the allowed paths")
        else:
            base = Path(name).name
            if RESTRICTED_TYPE.search(base) or (
                Path(base).suffix not in CODE_SUFFIXES and RESTRICTED_DOC.search(base)
            ):
                problems.append(f"{path.name}: {name} looks like a restricted file")
    if not names:
        problems.append(f"{path.name}: empty package")
    return problems


def main(argv: list[str]) -> int:
    paths = [Path(a) for a in argv]
    if not paths:
        print("usage: verify_dist.py dist/*", file=sys.stderr)
        return 2
    problems = [p for path in paths for p in check(path)]
    if problems:
        print("REJECTED:", file=sys.stderr)
        for p in problems:
            print("  " + p, file=sys.stderr)
        return 1
    for path in paths:
        print(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
