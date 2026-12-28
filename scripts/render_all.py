"""Build and UX-lint all C_JSD study decks from content/ into decks/ using sap_pptx_template."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

from lxml import etree

from style_sap_joule import add_image_captions, apply_sap_joule_chrome, replace_local_figures

WORKSPACE = Path(__file__).resolve().parent.parent
TEMPLATE_REPO = Path(os.environ.get("SAP_PPTX_TEMPLATE_DIR", r"C:\my_drive\Portafolio\sap_pptx_template"))
RENDER_SCRIPT = TEMPLATE_REPO / "scripts" / "render_from_json.py"
LINT_SCRIPT = TEMPLATE_REPO / "scripts" / "ux_lint.py"
MAX_PPTX_MB = 5.0

DECKS = [
    ("content/01-exam-route-and-business-ai.json", "decks/01_Ruta_Examen_C_JSD_y_SAP_Business_AI.pptx"),
    ("content/02-joule-studio-and-ibd.json", "decks/02_Joule_Studio_e_Intent_Based_Development.pptx"),
    ("content/03-custom-agents-guardrails-testing.json", "decks/03_Agentes_IA_Personalizados_Guardrails_y_Testing.pptx"),
    ("content/04-lob-extensions-mcp-hooks.json", "decks/04_Extension_Agentes_SAP_LoB_MCP_y_Hooks.pptx"),
    ("content/05-n8n-workflows-and-governance.json", "decks/05_Orquestacion_n8n_Workflows_y_Gobernanza_GRC.pptx"),
    ("content/06-avatar-defense-simulator.json", "decks/06_Simulador_Defensa_Avatar_IA_y_Cheat_Sheet.pptx"),
    ("content/07-express-review-and-cheat-sheet.json", "decks/07_Repaso_Expres_y_Hoja_de_1_Pagina.pptx"),
    ("content/08-practical-exam-mock.json", "decks/08_Simulacro_Examen_Practico_C_JSD.pptx"),
    ("content/09-illustrated-gallery.json", "decks/09_Galeria_Ilustrada_Joule_Studio.pptx"),
    ("content/10-build-your-agent-lab.json", "decks/10_Laboratorio_Construye_tu_Agente.pptx"),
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


def check_ooxml(pptx_path: Path) -> list[str]:
    """Validate XML parsing, shape IDs, animation spids, and relationships inside a compiled .pptx."""
    issues: list[str] = []
    with zipfile.ZipFile(pptx_path) as z:
        names = set(z.namelist())
        for name in sorted(names):
            if name.endswith((".xml", ".rels")):
                try:
                    etree.fromstring(z.read(name))
                except etree.XMLSyntaxError as err:
                    issues.append(f"{name}: XML parse error: {err}")

        slides = sorted(n for n in names if n.startswith("ppt/slides/slide") and n.endswith(".xml"))
        for slide_name in slides:
            root = etree.fromstring(z.read(slide_name))
            ids = [el.get("id") for el in root.xpath(".//*[local-name()='cNvPr']")]
            dups = sorted({x for x in ids if ids.count(x) > 1})
            if dups:
                issues.append(f"{slide_name}: duplicate cNvPr ids {dups}")
            spids = set(ids)
            for el in root.xpath(".//*[local-name()='timing']//*[@spid]"):
                spid = el.get("spid")
                if spid not in spids:
                    issues.append(f"{slide_name}: dangling timing {etree.QName(el).localname} spid={spid}")

            rels_path = slide_name.replace("ppt/slides/", "ppt/slides/_rels/") + ".rels"
            rels = etree.fromstring(z.read(rels_path))
            rel_map = {r.get("Id"): r.get("Target") for r in rels}
            for rid in set(root.xpath(".//@*[local-name()='embed' or local-name()='link' or local-name()='id']")):
                if rid and rid.startswith("rId") and rid not in rel_map:
                    issues.append(f"{slide_name}: missing rel {rid}")
            for rid, tgt in rel_map.items():
                if tgt.startswith("http"):
                    continue
                resolved = "ppt/" + tgt[3:] if tgt.startswith("../") else "ppt/slides/" + tgt
                if resolved not in names:
                    issues.append(f"{slide_name}: broken rel target {rid} -> {resolved}")

        pres = etree.fromstring(z.read("ppt/presentation.xml"))
        pres_sld_ids = {el.get("id") for el in pres.xpath(".//*[local-name()='sldIdLst']/*[local-name()='sldId']")}
        for sec_sld in pres.xpath(".//*[local-name()='sectionLst']//*[local-name()='sldId']"):
            if sec_sld.get("id") not in pres_sld_ids:
                issues.append(f"ppt/presentation.xml: section references unknown sldId {sec_sld.get('id')}")
    return issues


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

        spec = json.loads(src.read_text(encoding="utf-8"))
        apply_sap_joule_chrome(dst, TEMPLATE_REPO)
        replace_local_figures(dst, spec, WORKSPACE)
        add_image_captions(dst, spec)

        ooxml_issues = check_ooxml(dst)
        if ooxml_issues:
            any_fail = True
            for issue in ooxml_issues:
                print("  OOXML:", issue)

        size_mb = dst.stat().st_size / (1024 * 1024)
        print(f"  Size: {size_mb:.2f} MB")
        if size_mb > MAX_PPTX_MB:
            any_fail = True
            print(f"  SIZE ERROR: {dst.name} exceeds {MAX_PPTX_MB:.1f} MB limit")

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
