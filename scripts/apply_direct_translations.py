from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAR_PATTERN = re.compile(r"\{[a-zA-Z_][a-zA-Z0-9_]*\}")
TOKEN_PATTERN = re.compile(r"\{\{[a-zA-Z0-9_.]+\}\}")
BADGE_URL = "https://colab.research.google.com/assets/colab-badge.svg"
PROTECTED_CODES = {"en", "ja"}
DEFAULT_SOURCE = "Full translation machine-generated from English canonical source; review recommended."


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_placeholders(code: str, merged: dict[str, str], canonical: dict[str, str]) -> list[str]:
    errs: list[str] = []
    expected_keys = set(canonical)
    actual_keys = set(merged)
    if actual_keys != expected_keys:
        missing = sorted(expected_keys - actual_keys)
        extra = sorted(actual_keys - expected_keys)
        errs.append(f"{code}: placeholder key mismatch (missing={missing}, extra={extra})")
        return errs
    for key, en_val in canonical.items():
        val = merged[key]
        if not isinstance(val, str) or not val.strip():
            errs.append(f"{code}: empty placeholder {key}")
            continue
        if TOKEN_PATTERN.search(val):
            errs.append(f"{code}: unexpanded template token in {key}")
        if key == "intro_markdown":
            if "Haas-ja-v1.5" not in val:
                errs.append(f"{code}: intro_markdown missing Haas-ja-v1.5")
            if "Haas-ja-v1.0" in val:
                errs.append(f"{code}: intro_markdown still references Haas-ja-v1.0")
            continue
        en_vars = set(VAR_PATTERN.findall(en_val))
        tr_vars = set(VAR_PATTERN.findall(val))
        if en_vars != tr_vars:
            errs.append(f"{code}: format variable mismatch in {key}: expected {sorted(en_vars)}, got {sorted(tr_vars)}")
        if en_val.startswith("# @title ") and not val.startswith("# @title "):
            errs.append(f"{code}: {key} must start with '# @title '")
        elif en_val.startswith("# @markdown ") and not val.startswith("# @markdown "):
            errs.append(f"{code}: {key} must start with '# @markdown '")
        elif en_val.startswith("# ") and not val.startswith("#"):
            errs.append(f"{code}: {key} must start with '#' comment prefix")
    return errs


def main() -> int:
    parser = argparse.ArgumentParser(description="Merge direct translation patch JSON files into locales/*.json.")
    parser.add_argument("patches", nargs="+", type=Path, help="Patch JSON file(s) mapping lang code -> {placeholders, readme_markdown}")
    parser.add_argument("--locales-dir", type=Path, default=ROOT / "locales", help="Path to locales directory")
    parser.add_argument("--dry-run", action="store_true", help="Validate only without writing files")
    args = parser.parse_args()

    locales_dir: Path = args.locales_dir
    en = load_json(locales_dir / "en.json")
    canonical_placeholders: dict[str, str] = en["placeholders"]
    canonical_hash: str = en["canonical_source_sha256"]

    errors: list[str] = []
    updated_codes: list[str] = []

    for patch_path in args.patches:
        patch_data = load_json(patch_path)
        for code, entry in patch_data.items():
            if code in PROTECTED_CODES:
                errors.append(f"{patch_path.name}: refusing to overwrite protected locale {code}")
                continue
            target_path = locales_dir / f"{code}.json"
            if not target_path.exists():
                errors.append(f"{patch_path.name}: target locale file missing: {target_path}")
                continue
            locale = load_json(target_path)
            merged_placeholders = dict(locale.get("placeholders", {}))
            merged_placeholders.update(entry.get("placeholders", {}))

            errs = validate_placeholders(code, merged_placeholders, canonical_placeholders)
            readme = entry.get("readme_markdown", "")
            expected_link = f"notebooks/Haas_Japanese_Colab_{code}.ipynb"
            if not isinstance(readme, str) or expected_link not in readme:
                errs.append(f"{code}: readme_markdown missing localized notebook link {expected_link}")
            if BADGE_URL not in readme:
                errs.append(f"{code}: readme_markdown missing Colab badge SVG URL")
            if TOKEN_PATTERN.search(readme):
                errs.append(f"{code}: readme_markdown contains unexpanded template token")
            if "Haas-ja-v1.0" in readme:
                errs.append(f"{code}: readme_markdown still references Haas-ja-v1.0")
            if errs:
                errors.extend(errs)
                continue

            locale["canonical"] = False
            locale["status"] = "machine-translated"
            locale["translation_source"] = entry.get("translation_source", DEFAULT_SOURCE)
            locale["canonical_source_sha256"] = canonical_hash
            locale["placeholders"] = {k: merged_placeholders[k] for k in canonical_placeholders}
            locale["readme_markdown"] = readme

            if not args.dry_run:
                target_path.write_text(
                    json.dumps(locale, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8",
                    newline="\n",
                )
            updated_codes.append(code)

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    action = "Validated (dry-run)" if args.dry_run else "Updated"
    print(f"{action} {len(updated_codes)} locale(s): {', '.join(updated_codes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
