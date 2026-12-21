"""Usage: python -m finance_demo PATH_TO_SCENARIO.json"""

import argparse
import json
import sys
from pathlib import Path

from .forecast import evaluate


def main():
    parser = argparse.ArgumentParser(description="Evaluate one offline synthetic finance scenario.")
    parser.add_argument("scenario", type=Path)
    args = parser.parse_args()
    try:
        # Reject duplicate keys rather than silently accepting the last value.
        def unique_keys(pairs):
            value = {}
            for key, item in pairs:
                if key in value:
                    raise ValueError(f"Duplicate JSON key: {key}")
                value[key] = item
            return value

        def reject_constant(value):
            raise ValueError(f"Nonstandard JSON constant: {value}")

        request = json.loads(
            args.scenario.read_text(encoding="utf-8"),
            object_pairs_hook=unique_keys,
            parse_constant=reject_constant,
        )
        result = evaluate(request)
    except (OSError, ValueError) as error:
        print(f"Cannot read scenario: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
    return (
        0
        if result["status"]
        in ("completed", "completed_with_warnings", "needs_selection", "blocked_validation")
        else 2
    )


if __name__ == "__main__":
    raise SystemExit(main())
