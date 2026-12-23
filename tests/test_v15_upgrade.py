from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANONICAL_NB = ROOT / "notebooks" / "Haas_Japanese_Colab_en.ipynb"
JA_NB = ROOT / "notebooks" / "Haas_Japanese_Colab_ja.ipynb"
TEMPLATE_NB = ROOT / "notebook_template" / "Haas_Japanese_Colab.template.ipynb"
EN_LOCALE = ROOT / "locales" / "en.json"
JA_LOCALE = ROOT / "locales" / "ja.json"
SOURCE_README = ROOT / "source" / "README.en.md"
ROOT_README = ROOT / "README.md"
VERSION_FILE = ROOT / "VERSION"
APPLY_SCRIPT = ROOT / "scripts" / "apply_direct_translations.py"

NEW_PLACEHOLDER_KEYS = {
    "settings.style_heading",
    "settings.style_help",
    "settings.fast_heading",
    "settings.fast_help",
    "settings.focus_heading",
    "settings.focus_help",
    "settings.focus_path",
    "settings.vocab_heading",
    "settings.vocab_help",
    "errors.output_style",
    "errors.focus_missing",
    "errors.focus_unsupported",
    "errors.focus_no_file",
    "errors.vocab_format",
    "messages.focus_upload",
    "messages.focus_selected",
    "messages.fast_enabled",
    "messages.focus_embedded",
    "messages.vocab_loaded",
}

EXPECTED_RUNTIME_TOKENS = (
    'MODEL_ID = "third-intelligence/Haas-ja-v1.5"',
    'TRANSFORMERS_VERSION = "4.57.6"',
    "e8764a8b01a3db66b1260eb43b424c3a3536828a",
    'os.environ["USE_TF"] = "0"',
    'os.environ["USE_FLAX"] = "0"',
    'os.environ["TRANSFORMERS_NO_TF"] = "1"',
    'OUTPUT_STYLE = "intended"',
    "USE_FAST_ENGINE = False",
    "ENABLE_FOCUS_MODE = False",
    'FOCUS_SPEAKER_PATH = ""',
    'CUSTOM_VOCABULARY = ""',
    "asr_model.set_mode(OUTPUT_STYLE)",
    "haas_asr.fast.accelerate(",
    "haas_asr.embed_speaker(",
    "haas_asr.Vocabulary(",
    "haas_asr.transcribe(",
    "split_at_quiet_points(",
    'TIMESTAMP_MODE = "subtitle"',
    "SAVE_OUTPUTS_TO_GOOGLE_DRIVE = False",
    "approximate_chunk_bounds",
    "importlib.invalidate_caches()",
)


def _load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _extract_code(nb_path: Path) -> str:
    nb = _load_json(nb_path)
    return "\n".join(
        "".join(cell.get("source", []))
        for cell in nb.get("cells", [])
        if cell.get("cell_type") == "code"
    )


def _extract_helper_fn(nb_path: Path, fn_name: str):
    nb = _load_json(nb_path)
    helper_src = "".join(nb["cells"][4]["source"])
    ns = {"re": re}
    tree = ast.parse(helper_src)
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == fn_name:
            mod = ast.Module(body=[node], type_ignores=[])
            exec(compile(mod, str(nb_path), "exec"), ns)
            return ns[fn_name]
    raise AssertionError(f"{fn_name} not found in helper cell")


class TestV15Upgrade(unittest.TestCase):
    def test_version_is_v1_5_0(self):
        self.assertEqual(VERSION_FILE.read_text(encoding="utf-8").strip(), "v1.5.0")

    def test_canonical_notebook_runtime_invariants_and_no_v1_0(self):
        nb = _load_json(CANONICAL_NB)
        self.assertEqual(nb["metadata"]["haas_ja_colab"]["version"], "v1.5.0")
        code = _extract_code(CANONICAL_NB)
        for token in EXPECTED_RUNTIME_TOKENS:
            self.assertIn(token, code, f"Missing runtime invariant: {token}")
        self.assertNotIn("Haas-ja-v1.0", code)
        self.assertNotIn("acc614f68769dcbfae9dba96b48439c4a66295af", code)
        self.assertNotIn("torch.cuda.empty_cache()", code)

    def test_all_notebook_code_cells_parse_and_have_clean_metadata(self):
        for nb_path in (CANONICAL_NB, JA_NB):
            self.assertTrue(nb_path.exists(), f"Missing notebook: {nb_path}")
            nb = _load_json(nb_path)
            self.assertEqual(len(nb["cells"]), 8)
            for idx, cell in enumerate(nb["cells"]):
                if cell["cell_type"] != "code":
                    continue
                src = "".join(cell["source"])
                ast.parse(src)
                self.assertEqual(cell["metadata"]["cellView"], "form", f"{nb_path.name} cell {idx}")
                self.assertIsNone(cell["execution_count"])
                self.assertEqual(cell["outputs"], [])

    def test_locales_en_and_ja_have_v1_5_keys_and_matching_hash(self):
        en = _load_json(EN_LOCALE)
        ja = _load_json(JA_LOCALE)
        self.assertTrue(NEW_PLACEHOLDER_KEYS.issubset(set(en["placeholders"])))
        self.assertEqual(set(en["placeholders"]), set(ja["placeholders"]))
        self.assertIn("Haas-ja-v1.5", en["placeholders"]["intro_markdown"])
        self.assertIn("Haas-ja-v1.5", ja["placeholders"]["intro_markdown"])
        self.assertNotIn("Haas-ja-v1.0", en["placeholders"]["intro_markdown"])
        self.assertNotIn("Haas-ja-v1.0", ja["placeholders"]["intro_markdown"])
        self.assertNotIn("Haas-ja-v1.0", en["readme_markdown"])
        self.assertNotIn("Haas-ja-v1.0", ja["readme_markdown"])

        payload = json.dumps(
            {"placeholders": en["placeholders"], "readme_markdown": en["readme_markdown"]},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        expected_hash = hashlib.sha256(payload).hexdigest()
        self.assertEqual(en["canonical_source_sha256"], expected_hash)
        self.assertEqual(ja["canonical_source_sha256"], expected_hash)
        self.assertEqual(en["readme_markdown"], SOURCE_README.read_text(encoding="utf-8"))
        self.assertEqual(ja["readme_markdown"], ROOT_README.read_text(encoding="utf-8"))

    def test_format_variables_preserved_between_en_and_ja(self):
        en = _load_json(EN_LOCALE)["placeholders"]
        ja = _load_json(JA_LOCALE)["placeholders"]
        var_pat = re.compile(r"\{[a-zA-Z_][a-zA-Z0-9_]*\}")
        for key, en_val in en.items():
            if key == "intro_markdown":
                continue
            self.assertEqual(
                set(var_pat.findall(en_val)),
                set(var_pat.findall(ja[key])),
                f"Format variable mismatch in {key}",
            )

    def test_parse_custom_vocabulary_behavior(self):
        fn = _extract_helper_fn(CANONICAL_NB, "parse_custom_vocabulary")
        self.assertEqual(fn(""), {})
        self.assertEqual(fn("   "), {})
        self.assertEqual(
            fn("Haas=ハース,ハウス; Third Intelligence=サードインテリジェンス"),
            {
                "Haas": ["ハース", "ハウス"],
                "Third Intelligence": ["サードインテリジェンス"],
            },
        )
        self.assertEqual(
            fn("ハース＝ハース、はーす；固有語"),
            {"ハース": ["ハース", "はーす"], "固有語": []},
        )
        self.assertEqual(
            fn("Haas=ハース\nHaas=ハウス,ハース"),
            {"Haas": ["ハース", "ハウス"]},
        )
        with self.assertRaises(ValueError):
            fn("=ハース")

    def test_template_contains_placeholders_and_no_hardcoded_v1_0(self):
        tpl_text = TEMPLATE_NB.read_text(encoding="utf-8")
        self.assertNotIn("Haas-ja-v1.0", tpl_text)
        for key in (
            "{{settings.style_heading}}",
            "{{settings.fast_heading}}",
            "{{settings.focus_heading}}",
            "{{settings.vocab_heading}}",
            "{{messages.vocab_loaded}}",
        ):
            self.assertIn(key, tpl_text)

    def test_apply_direct_translations_merges_and_validates(self):
        self.assertTrue(APPLY_SCRIPT.exists(), "apply_direct_translations.py missing")
        en = _load_json(EN_LOCALE)
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            loc_dir = tmp_root / "locales"
            loc_dir.mkdir()
            (loc_dir / "en.json").write_text(json.dumps(en, ensure_ascii=False, indent=2), encoding="utf-8")
            # Seed a stale v1.0-like locale for 'fr'
            fr_old = {
                "language": "fr",
                "english_name": "French",
                "native_name": "français",
                "direction": "ltr",
                "canonical": False,
                "status": "stale-machine-translated",
                "translation_source": "old",
                "canonical_source_sha256": "stale",
                "placeholders": {k: v for k, v in en["placeholders"].items() if k not in NEW_PLACEHOLDER_KEYS},
                "readme_markdown": "old readme",
            }
            (loc_dir / "fr.json").write_text(json.dumps(fr_old, ensure_ascii=False, indent=2), encoding="utf-8")

            patch = {
                "fr": {
                    "placeholders": {
                        "intro_markdown": en["placeholders"]["intro_markdown"].replace("English", "French"),
                        "settings.decoder_help": "# @markdown - Haas-ja-v1.5 utilise uniquement TDT.",
                        **{k: en["placeholders"][k] for k in NEW_PLACEHOLDER_KEYS},
                    },
                    "readme_markdown": en["readme_markdown"].replace(
                        "Haas_Japanese_Colab_en.ipynb", "Haas_Japanese_Colab_fr.ipynb"
                    ),
                }
            }
            patch_path = tmp_root / "patch.json"
            patch_path.write_text(json.dumps(patch, ensure_ascii=False, indent=2), encoding="utf-8")

            cp = subprocess.run(
                [sys.executable, str(APPLY_SCRIPT), "--locales-dir", str(loc_dir), str(patch_path)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(cp.returncode, 0, cp.stderr + cp.stdout)
            fr_new = _load_json(loc_dir / "fr.json")
            self.assertEqual(fr_new["status"], "machine-translated")
            self.assertEqual(fr_new["canonical_source_sha256"], en["canonical_source_sha256"])
            self.assertEqual(set(fr_new["placeholders"]), set(en["placeholders"]))
            self.assertIn("Haas_Japanese_Colab_fr.ipynb", fr_new["readme_markdown"])


    def test_unique_stem_prevents_output_collisions(self):
        nb = _load_json(CANONICAL_NB)
        helper_src = "".join(nb["cells"][4]["source"])
        ns = {"re": re, "Path": Path}
        tree = ast.parse(helper_src)
        for node in tree.body:
            if isinstance(node, ast.FunctionDef) and node.name in {"safe_stem", "unique_stem"}:
                exec(compile(ast.Module(body=[node], type_ignores=[]), str(CANONICAL_NB), "exec"), ns)
        unique_stem = ns["unique_stem"]
        used: set[str] = set()
        self.assertEqual(unique_stem(Path("/a/meeting.mp3"), used), "meeting")
        self.assertEqual(unique_stem(Path("/b/meeting.wav"), used), "meeting_2")
        self.assertEqual(unique_stem(Path("/c/meeting.mp4"), used), "meeting_3")
        self.assertEqual(unique_stem(Path("/c/other.wav"), used), "other")

    def test_drive_subpath_and_output_dir_cleanup_invariants(self):
        code = _extract_code(CANONICAL_NB)
        self.assertIn(r'.lstrip("/\\")', code)
        self.assertIn("shutil.rmtree(output_root)", code)
        self.assertIn('"timing_source"', code)
        self.assertIn("unique_stem(", code)


if __name__ == "__main__":
    unittest.main()
