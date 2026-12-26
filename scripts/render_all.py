"""Build and UX-lint all C_JSD study decks from content/ into decks/ using sap_pptx_template."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from style_sap_joule import add_image_captions, apply_sap_joule_chrome

WORKSPACE = Path(__file__).resolve().parent.parent
TEMPLATE_REPO = Path(os.environ.get("SAP_PPTX_TEMPLATE_DIR", r"C:\my_drive\Portafolio\sap_pptx_template"))
RENDER_SCRIPT = TEMPLATE_REPO / "scripts" / "render_from_json.py"
LINT_SCRIPT = TEMPLATE_REPO / "scripts" / "ux_lint.py"

DECKS = [
    ("content/01-exam-route-and-business-ai.json", "decks/01_Ruta_Examen_C_JSD_y_SAP_Business_AI.pptx"),
    ("content/02-joule-studio-and-ibd.json", "decks/02_Joule_Studio_e_Intent_Based_Development.pptx"),
    ("content/03-custom-agents-guardrails-testing.json", "decks/03_Agentes_IA_Personalizados_Guardrails_y_Testing.pptx"),
    ("content/04-lob-extensions-mcp-hooks.json", "decks/04_Extension_Agentes_SAP_LoB_MCP_y_Hooks.pptx"),
    ("content/05-n8n-workflows-and-governance.json", "decks/05_Orquestacion_n8n_Workflows_y_Gobernanza_GRC.pptx"),
    ("content/06-avatar-defense-simulator.json", "decks/06_Simulador_Defensa_Avatar_IA_y_Cheat_Sheet.pptx"),
    ("content/07-express-review-and-cheat-sheet.json", "decks/07_Repaso_Expres_y_Hoja_de_1_Pagina.pptx"),
]

FORBIDDEN = [";", "\u2014", "\u2022", "\u00b7", "~", "'"]


def check_punctuation(json_path: Path) -> list[str]:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    hits: list[str] = []

    def walk(obj, path=""):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == "notas":
                    continue
                walk(v, f"{path}.{k}")
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                walk(v, f"{path}[{i}]")
        elif isinstance(obj, str):
            for ch in FORBIDDEN:
                if ch in obj:
                    hits.append(f"{path}: forbidden {ch!r} in {obj!r}")

    walk(data)
    return hits


def main() -> int:
    any_fail = False
    (WORKSPACE / "decks").mkdir(parents=True, exist_ok=True)
    for src_rel, dst_rel in DECKS:
        src = WORKSPACE / src_rel
        dst = WORKSPACE / dst_rel
        print(f"\n=== {src.name} ===")
        punct_hits = check_punctuation(src)
        if punct_hits:
            any_fail = True
            for h in punct_hits:
                print("  PUNCT:", h)

        r = subprocess.run(
            [sys.executable, str(RENDER_SCRIPT), "--input", str(src), "--output", str(dst)],
            cwd=str(TEMPLATE_REPO),
            capture_output=True,
            text=True,
        )
        if r.stdout.strip():
            print(" ", r.stdout.strip())
        if r.returncode != 0:
            any_fail = True
            print("  RENDER ERROR:", r.stderr.strip())
            continue

        apply_sap_joule_chrome(dst, TEMPLATE_REPO)
        add_image_captions(dst, json.loads(src.read_text(encoding="utf-8")))

        l = subprocess.run(
            [sys.executable, str(LINT_SCRIPT), str(dst)],
            cwd=str(TEMPLATE_REPO),
            capture_output=True,
            text=True,
        )
        if l.stdout.strip():
            for line in l.stdout.strip().splitlines():
                print(" ", line)
        if l.stderr.strip():
            for line in l.stderr.strip().splitlines():
                print("  LINT STDERR:", line)
        if l.returncode != 0:
            any_fail = True
            print(f"  LINT FAILED (exit {l.returncode})")

    return 1 if any_fail else 0


if __name__ == "__main__":
    raise SystemExit(main())
