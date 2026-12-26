# scripts

Build and UX-lint automation for this repository.

## What goes here

- `render_all.py`: Validates punctuation in `content/01-*.json` through `content/07-*.json`, compiles each deck into `decks/*.pptx` using the sibling `sap_pptx_template` repository (`SAP_PPTX_TEMPLATE_DIR`), applies the SAP Joule Studio structural chrome, and runs `ux_lint.py` on every generated file.
- `style_sap_joule.py`: Post-render framing pass adding the SAP Deep Cobalt / Joule Indigo spine, Horizon Mist canvas, and header/footer dividers to differentiate decks from GCP layouts while keeping `ux_lint.py` at zero errors. It also writes the optional `visual.pie` text of a `concepto_visual` slide as a caption under its picture.

## Usage

```powershell
python scripts/render_all.py
```
