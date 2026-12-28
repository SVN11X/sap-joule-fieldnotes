# Goals

<!-- Written by the owner. AI tools may format or translate this file, never invent its content. -->

## Vision

Provide clear, plain-language Spanish study fieldnotes and modular PowerPoint decks (preserving official SAP English terms) so learners can prepare for and pass the SAP Certified - Joule Studio Developer (`C_JSD`) scenario-based exam.

## Users

Spanish-speaking developers, consultants, students, and learners starting with zero SAP background (including learners who benefit from short, structured, attention-friendly study blocks) preparing for the `C_JSD` Practice System and live AI roleplay exam.

## Objectives

1. Cover all four official `C_JSD` exam areas (intent-based development, building and extending AI agents, grounding agents in SAP business context, and deployment and lifecycle management) across plain-language fieldnotes and ten compiled PowerPoint decks.
2. Prepare candidates to defend their real Joule Studio builds in English across the 24-question (3 x 8) roleplay format using original practice cases, pronunciation guides, and 13 clearly labelled AI-generated UI illustrations.
3. Keep every technical claim traced to official SAP Learning, SAP Help Portal, SAP Community, or verified exam-run evidence in `bibliography/references.json` and `docs/assumptions.md`.
4. Maintain reproducible single-command compilation and zero-warning UX linting for all versioned `.pptx` decks.

## Non-goals

- Never reproduce verbatim live exam questions, exam transcripts, or confidential SAP Practice System prompts.
- Never commit personal data, credentials, private session exports, or unlabelled images that imitate official SAP screenshots.
- Do not provision or host a live SAP BTP or Joule Studio environment (completed inside the official SAP Learning Practice System).
- Do not replace official SAP Learning courses or the Practice System exercise guide.

## Success criteria

- `python scripts/render_all.py` builds all 10 `.pptx` decks with 0 errors and 0 warnings in `ux_lint.py`.
- `standard.py check .` passes with 0 errors and 0 warnings.
- Every figure in `figures/` carries its AI-generated disclaimer strip, a matching `.md` source note, and a valid link in `content/09-galeria-ilustrada.md`.
- Verified by the repository author passing `C_JSD_2610` with 80 % (4/5 across all three rubric areas) on December 26, 2026.

## Priorities

1. Accuracy and exam integrity over completeness (never invent facts or copy live exam content).
2. Plain-language clarity and attention-friendly structure over exhaustive jargon.
3. Verifiable official sources and explicit assumption tracking over unverified claims.
4. Ready-to-download `.pptx` decks in `decks/` over minimal git binary history (per `docs/decisions/0001-version-compiled-decks.md`).

## Constraints

- Study content in `content/` is written in Spanish (`content_language: es`) with official SAP English terminology, and all `README.md` files default to Spanish with an English twin `README.en.md` alongside each one, while repository metadata, `docs/`, commits, and pull requests stay in English.
- Compiled `.pptx` decks depend on the local sibling `sap_pptx_template` repository (`SAP_PPTX_TEMPLATE_DIR`) and must be rebuilt and committed with any `content/*.json` change.
- Citations follow APA style in `bibliography/references.json`, text files use UTF-8 with LF line endings, and prose avoids em dashes and semicolons as separators.
- The free-campaign voucher deadline is December 31, 2026, with the exam moving to the commercial portfolio from January 1, 2027.
