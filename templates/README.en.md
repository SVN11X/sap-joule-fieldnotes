> [Versión en español](README.md)

# templates

Presentation design system reference for compiling `content/*.json` into PowerPoint decks (`.pptx`).

## Design system

All ten slide decks are compiled using the external **SAP Horizon Executive 2026** repository (`sap_pptx_template`):

- **Local sibling path:** `../sap_pptx_template` (configurable via `SAP_PPTX_TEMPLATE_DIR`)
- **Slide masters:** `M01_Cover_Dark` to `M12_Decision_Closure`
- **Typography:** SAP `72 Brand` (titles), `72` (body), and `72 Mono` (code/logs)
- **Learning mode:** `aprendizaje_sap` with click-to-reveal quizzes and progressive steps
- **UX validation:** `scripts/ux_lint.py` enforced at zero errors and zero warnings

Keep `sap_pptx_template` unmodified; do not copy its binaries into this folder.
