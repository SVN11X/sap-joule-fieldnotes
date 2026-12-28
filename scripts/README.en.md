> [Versión en español](README.md)

# scripts

Build and UX-lint automation for this repository.

## What goes here

- `render_all.py`: Validates punctuation in `content/01-*.json` through `content/10-*.json`, compiles each deck into `decks/*.pptx` using the sibling `sap_pptx_template` repository (`SAP_PPTX_TEMPLATE_DIR`), applies the SAP Joule Studio structural chrome, embeds local figures for Module 09, enforces the 5 MB file limit, and runs `ux_lint.py` on every generated file.
- `style_sap_joule.py`: Post-render pass adding the SAP Deep Cobalt / Joule Indigo spine, Horizon Mist canvas, and header/footer dividers while keeping `ux_lint.py` at zero errors. It also embeds local `figures/` illustrations (`replace_local_figures`) and writes optional `visual.pie` captions under `concepto_visual` pictures.

## Usage

```powershell
python scripts/render_all.py
```
