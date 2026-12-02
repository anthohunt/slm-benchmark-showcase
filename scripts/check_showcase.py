"""Checks for the showcase repository: links, images and private data.

Run directly (`python scripts/check_showcase.py`) or through pytest.
Standard library only.
"""

from __future__ import annotations

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READMES = ("README.md", "README.fr.md")
MAX_IMAGE_BYTES = 500 * 1024

# Markdown links and images: [text](target) / ![alt](target)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")

PRIVATE_PATTERNS = {
    "e-mail address": re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
    "IPv4 address": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "local path": re.compile(r"(/home/\w|/Users/\w|[A-Za-z]:\\Users\\)"),
    # Spelled in pieces so this file does not contain the words it bans.
    "banned vendor name": re.compile(r"\b" + "de" + "ll" + r"\b", re.IGNORECASE),
    "school domain": re.compile("mines" + "-" + "albi", re.IGNORECASE),
    "API key": re.compile(r"\b(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"),
}
TEXT_SUFFIXES = {".md", ".svg", ".py", ".yml", ".yaml", ".txt", ".json"}


def tracked_files() -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    return [ROOT / line for line in out.splitlines() if line]


def links(readme: str) -> list[str]:
    return LINK_RE.findall((ROOT / readme).read_text(encoding="utf-8"))


def local_targets(readme: str) -> list[str]:
    return [t.split("#")[0] for t in links(readme) if not re.match(r"[a-z]+:", t)]


def check_local_links() -> list[str]:
    errors = []
    for readme in READMES:
        for target in local_targets(readme):
            if target and not (ROOT / target).exists():
                errors.append(f"{readme}: broken local link {target}")
    return errors


def check_readmes_match() -> list[str]:
    """Both languages show the same files and have the same number of sections."""
    errors = []
    targets = {
        r: sorted({t for t in local_targets(r) if t.startswith("docs/")}) for r in READMES
    }
    if targets[READMES[0]] != targets[READMES[1]]:
        errors.append(f"README local links differ: {targets}")
    headings = {
        r: len(re.findall(r"^#{1,3} ", (ROOT / r).read_text(encoding="utf-8"), re.M))
        for r in READMES
    }
    if len(set(headings.values())) != 1:
        errors.append(f"README section counts differ: {headings}")
    return errors


def check_images() -> list[str]:
    errors = []
    for path in sorted((ROOT / "docs").glob("*.webp")):
        data = path.read_bytes()
        if not (data[:4] == b"RIFF" and data[8:12] == b"WEBP"):
            errors.append(f"{path.name}: not a WebP file")
        if len(data) > MAX_IMAGE_BYTES:
            errors.append(f"{path.name}: {len(data)} bytes > {MAX_IMAGE_BYTES}")
    for path in sorted((ROOT / "docs").glob("*.svg")):
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            errors.append(f"{path.name}: invalid XML ({exc})")
            continue
        if root.find("{http://www.w3.org/2000/svg}title") is None:
            errors.append(f"{path.name}: missing <title> for screen readers")
    return errors


def check_private_data() -> list[str]:
    errors = []
    for path in tracked_files():
        if path.suffix not in TEXT_SUFFIXES or path.parent.name == "tests":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in PRIVATE_PATTERNS.items():
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                errors.append(f"{path.relative_to(ROOT)}:{line}: {label}")
    for path in tracked_files():
        if path.parts[len(ROOT.parts)] == ".claude":
            errors.append(f"{path.relative_to(ROOT)}: local tool settings are tracked")
    return errors


CHECKS = (check_local_links, check_readmes_match, check_images, check_private_data)


def main() -> int:
    errors = [e for check in CHECKS for e in check()]
    for error in errors:
        print(error)
    print("OK" if not errors else f"{len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
