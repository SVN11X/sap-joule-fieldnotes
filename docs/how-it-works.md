# How it works

<!-- An AI tool may draft this file from the real code, never from a guess. It stays a draft until the owner confirms it. Update it in the same change that alters the main flow. Paths in backticks must exist: the check reads them. -->

## From start to finish

```mermaid
flowchart LR
    A["content/01..10-*.json"] --> B["scripts/render_all.py"]
    C["templates/ (sap_pptx_template)"] --> B
    F["figures/*.jpg"] --> S["scripts/style_sap_joule.py"]
    B --> S
    S --> D["decks/*.pptx (SAP Horizon 2026)"]
    D --> E["ux_lint.py (0 errors / 0 warnings)"]
```

1. Ten numbered JSON module specifications live in `content/` (`content/01-exam-route-and-business-ai.json` through `content/10-build-your-agent-lab.json`), written in Spanish (`content_language: es`) with official SAP English terminology preserved.
2. Source citations and APA references live in a single bibliography at `bibliography/references.json`.
3. `scripts/render_all.py` checks visible text punctuation, compiles each module via the sibling `sap_pptx_template` engine (`SAP_PPTX_TEMPLATE_DIR`), applies `scripts/style_sap_joule.py` (which also embeds compressed copies of `figures/` illustrations into Module 09), checks the 5 MB limit, and writes the compiled `.pptx` files into `decks/`, which is versioned so readers can download them from GitHub.
4. Immediately after compiling each deck, `scripts/render_all.py` runs `ux_lint.py` from `sap_pptx_template` to enforce layout, contrast, density, acronym footnotes, and animation rules.

## Parts

- `content/`: Zero-knowledge written companion fieldbook (`content/00-guia-completa-desde-cero.md`), ten numbered JSON deck specifications covering the full `C_JSD` exam blueprint (`content/01-exam-route-and-business-ai.json` to `content/10-build-your-agent-lab.json`), and three complementary Markdown guides (`content/08-simulacro-examen-practico.md`, `content/09-galeria-ilustrada.md`, `content/10-laboratorio-construye-tu-agente.md`). Module 07 is a short express review with a one-page cheat sheet.
- `bibliography/`: Single APA reference catalog (`bibliography/references.json`) of official SAP Learning, SAP Help Portal, SAP Developer Center, and SAP Community guides.
- `templates/`: Design-system pointer (`templates/README.md`) documenting the sibling `sap_pptx_template` repository (SAP Horizon Executive 2026, masters `M01`–`M12`, `aprendizaje_sap` mode).
- `scripts/`: Single-command build and UX-lint runner (`scripts/render_all.py`) and Joule Studio visual pass (`scripts/style_sap_joule.py`).
- `decks/`: The ten compiled `.pptx` decks, committed together with the `content/` change they reflect (`decks/README.md`).
- `figures/`: 13 AI-generated illustrations for Module 09 and the written gallery, each with a source note of the same name (`figures/README.md`).
- `docs/`: Repository intent (`docs/goals.md`), shared terminology (`docs/glossary.md`), assumptions (`docs/assumptions.md`), decisions (`docs/decisions/`), third-party credits (`docs/credits.md`), and this guide (`docs/how-it-works.md`).

## Where to start reading

Open `README.md` (Spanish default) or `README.en.md` (English twin) first for the module index, exam deadlines, and build command, then open `content/01-exam-route-and-business-ai.json` or its compiled deck in `decks/`.

## Run it and check it

Build and UX-lint all ten PowerPoint decks with one command:

```powershell
python scripts/render_all.py
```

Verify repository compliance against SVN11X/standards v1:

```powershell
python <standard>/scripts/standard.py check .
```

## Not covered

- Automated GitHub Actions compilation of `.pptx` files (the sibling `sap_pptx_template` repository is resolved locally via `SAP_PPTX_TEMPLATE_DIR`).
- Automated Spanish spellchecking in CI (perform manual or editor spellcheck before publishing).
- Interactive hands-on SAP BTP / Joule Studio tenant provisioning (completed directly inside the official SAP Learning Practice System).
