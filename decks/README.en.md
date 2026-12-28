> [Versión en español](README.md)

# decks

The ten compiled study decks, ready to download and open in PowerPoint.

- Goes here: The `.pptx` files that `python scripts/render_all.py` writes, one per `content/01..10-*.json` spec.
- Does not go here: Hand-edited decks, other formats, or files that no spec in `content/` produces. Change the spec and compile again instead.
- Naming: the two-digit module number of the source spec, then the Spanish deck title in `Title_Case_With_Underscores`, for example `01_Ruta_Examen_C_JSD_y_SAP_Business_AI.pptx`. `scripts/render_all.py` sets each name.

Commit a regenerated deck in the same pull request as the `content/` change it reflects. Third-party images and icons inside the decks are credited in `docs/credits.md`.
