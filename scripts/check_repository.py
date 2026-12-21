"""Offline integrity check: local Markdown links, code fences, and JSON syntax."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def main():
    errors = []
    markdown_files = [
        path
        for folder in (
            ROOT,
            ROOT / "docs",
            ROOT / "examples",
            ROOT / "tests",
            ROOT / "governance",
            ROOT / "redaction",
            ROOT / ".github",
        )
        for path in folder.glob("*.md")
    ]
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        fence = None
        for number, line in enumerate(text.splitlines(), 1):
            match = re.match(r"^\s*(`{3,}|~{3,})", line)
            if match:
                marker = match.group(1)
                if fence is None:
                    fence = marker
                elif marker[0] == fence[0] and len(marker) >= len(fence):
                    fence = None
                continue
            if fence:
                continue
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", line):
                target = target.strip("<>")
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                destination = (path.parent / unquote(url.path)).resolve()
                if not destination.is_relative_to(ROOT) or not destination.exists():
                    errors.append(f"{path.relative_to(ROOT)}:{number}: broken local link: {target}")
        if fence:
            errors.append(f"{path.relative_to(ROOT)}: unclosed code fence")
    json_files = list((ROOT / "demos").rglob("*.json"))

    def reject_constant(value):
        raise ValueError(f"Nonstandard JSON constant: {value}")

    for path in json_files:
        try:
            json.loads(
                path.read_text(encoding="utf-8"),
                object_pairs_hook=unique_keys,
                parse_constant=reject_constant,
            )
        except ValueError as error:
            errors.append(f"{path.relative_to(ROOT)}: {error}")
    for error in errors:
        print(error, file=sys.stderr)
    print(
        f"Checked {len(markdown_files)} Markdown files and {len(json_files)} JSON files; {len(errors)} errors."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
