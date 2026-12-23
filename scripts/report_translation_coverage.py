from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from languages import CANONICAL, LANGUAGES

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    statuses: Counter[str] = Counter()
    for code in LANGUAGES:
        row = json.loads((ROOT / "locales" / f"{code}.json").read_text(encoding="utf-8"))
        statuses[row.get("status", "unknown")] += 1
    print(
        f"Set1 reference=183; publication locales={len(LANGUAGES)}; "
        f"translation targets={len(LANGUAGES) - 1}; canonical={CANONICAL}"
    )
    print(json.dumps(dict(sorted(statuses.items())), ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
