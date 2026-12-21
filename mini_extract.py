#!/usr/bin/env python3
"""mini_extract.py — a tiny, dependency-free field extractor.

Usage:
    python3 mini_extract.py sample_notice.txt
    python3 mini_extract.py your_doc.txt --config fields.sample.json

The config is a JSON object with a "fields" list. Each field has a "key"
and a list of regex "patterns" (tried in order, first match wins).
Python 3.9+ standard library only — no pip install.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_CONFIG = Path(__file__).with_name("fields.sample.json")


def clean(value: str) -> str:
    """Collapse whitespace and strip trailing punctuation."""
    value = re.sub(r"[\s\u3000]+", " ", value.strip())
    return re.sub(r"[，。；;、\s]+$", "", value)


def extract(text: str, fields: list[dict]) -> dict:
    data: dict[str, str] = {}
    missing: list[str] = []

    for field in fields:
        key = field["key"]
        value = ""
        for pattern in field.get("patterns", []):
            match = re.search(pattern, text)
            if match and match.group(1).strip():
                value = clean(match.group(1))
                break
        data[key] = value
        if field.get("required") and not value:
            missing.append(field.get("label", key))

    return {
        "data": data,
        "meta": {
            "field_count": len(fields),
            "matched_count": sum(1 for v in data.values() if v),
            "missing_required": missing,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract configured fields from a plain-text document."
    )
    parser.add_argument("input", help="path to a UTF-8 .txt file")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="fields JSON")
    args = parser.parse_args()

    try:
        text = Path(args.input).read_text(encoding="utf-8", errors="replace")
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(extract(text, config["fields"]), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())