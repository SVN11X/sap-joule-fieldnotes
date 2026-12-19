# 0001. Version the compiled decks in decks/

- Status: accepted
- Date: 2026-12-19
- Proposed by: Claude Code
- Accepted by: owner, in the chat that produced pull request #2

## Context

Readers need the `.pptx` decks, not the JSON specs. The decks were written to `build/`, which the standard `.gitignore` ignores, so they never reached GitHub. GitHub Actions cannot compile them because the `sap_pptx_template` design system lives only on the owner's machine.

## Decision

`scripts/render_all.py` writes the decks to a new top-level folder, `decks/`, declared in `.standard.yml`. The regenerated decks are committed in the same pull request as the `content/` change they reflect.

## Alternatives considered

- A GitHub Release with the decks attached: keeps binaries out of git history, but needs a release step after every change.
- A private Google Drive folder: keeps the decks private, but separates them from the repository.
- Force-adding files under the ignored `build/`: a later standard update to `.gitignore` could undo the exception.

## Consequences

Anyone can download the current decks from the repository. Every rebuild adds about 3.6 MB to the git history. A contributor who edits a spec and forgets to compile leaves a stale deck, so the README states the rule. To undo, point `scripts/render_all.py` back to `build/`, delete `decks/` and its entry in `.standard.yml`.
