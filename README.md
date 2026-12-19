# sap-joule-fieldnotes

Study fieldnotes and six modular PowerPoint study decks (in Spanish with official SAP English terminology) for the **SAP Certified - Joule Studio Developer (`C_JSD`)** scenario-based certification exam.

## Exam overview and critical rules

- **Campaign deadlines:** Claim the free voucher by **December 31, 2026**; complete the exam by **January 31, 2027**.
- **SAP Universal ID prerequisite:** Associate **two different email addresses** with your SAP Universal ID before registering.
- **24-hour clock rule:** The 24-hour timer starts when you enroll in the **Practice System** (not when claiming the voucher) and covers both hands-on exercises **and** the 2-hour live exam. Study all theory before opening the Practice System.
- **Roleplay format:** 2 hours, 60 % passing score, available in **Spanish** and English, structured in **3 blocks of 8 questions (24 questions)**: Practice Exercise 1, Practice Exercise 2, and conceptual questions on **SAP Business AI** and **SAP Autonomous Enterprise**.

## Study modules (`content/`)

Start with the plain-language companion guide `content/00-guia-completa-desde-cero.md` (zero prior SAP knowledge assumed), then open each interactive presentation in PowerPoint Slide Show mode (`F5`) to use click-by-click reveals, real code/JSON walkthroughs, active 2-minute breaks, and quizzes:

| Module | Source spec (`content/`) | Compiled output (`build/`) | Slides | Focus |
| :--- | :--- | :--- | :---: | :--- |
| 00 | `content/00-guia-completa-desde-cero.md` | Written fieldbook | N/A | Zero-jargon dictionary, verified 2023-2026 timeline, 6-step flow, 5 mock tests, logs, and C-A-G oral scripts |
| 01 | `content/01-exam-route-and-business-ai.json` | `build/01_Ruta_Examen_C_JSD_y_SAP_Business_AI.pptx` | 30 | SAP/ERP/Cloud/API/JSON from zero, 2023-2026 history, Maria's Invoice #90412 case, AI Core/Launchpad, Knowledge Graph, 24 h and 3x8 exam rules |
| 02 | `content/02-joule-studio-and-ibd.json` | `build/02_Joule_Studio_e_Intent_Based_Development.pptx` | 25 | Joule Studio UI, 6-step IBD flow, PRD & Spec bug hunt, Technical vs. Business Evaluations, HANA Memory, Idea Board/Draft/Sandbox/Deploy |
| 03 | `content/03-custom-agents-guardrails-testing.json` | `build/03_Agentes_IA_Personalizados_Guardrails_y_Testing.pptx` | 23 | 5-piece agent anatomy, chunking/vectors, 5-block prompt, prompt-injection lab, 5 mock tests, logs detective, Exercise 1 blueprint, ZIP fallback |
| 04 | `content/04-lob-extensions-mcp-hooks.json` | `build/04_Extension_Agentes_SAP_LoB_MCP_y_Hooks.pptx` | 23 | Extend vs. build duel, Agent Catalog & Clean Core Exercise 2 blueprint (`Critical`/`Urgent`/`Flag`), MCP (2024), A2A (2025), Hooks |
| 05 | `content/05-n8n-workflows-and-governance.json` | `build/05_Orquestacion_n8n_Workflows_y_Gobernanza_GRC.pptx` | 21 | SAP + n8n (May 12, 2026), n8n mockup & real Webhook payload, SAP AI Agent Hub airport-tower model, live Data Masking example, permissions |
| 06 | `content/06-avatar-defense-simulator.json` | `build/06_Simulador_Defensa_Avatar_IA_y_Cheat_Sheet.pptx` | 21 | Technical Readiness Checklist, 24 h schedule, 4 browser tabs, C-A-G formula, weak vs. winning answer duel, 3x8 oral drills, 7-day plan |

## Build and verify

All presentations are compiled with the sibling **SAP Horizon Executive 2026** design system (`sap_pptx_template`, configurable via `SAP_PPTX_TEMPLATE_DIR`) and audited with `ux_lint.py` at zero errors and zero warnings:

```powershell
python scripts/render_all.py
```

## References and citation style

Citations follow **APA** style. All official SAP Learning, SAP Help Portal, SAP Developer Center, and SAP Community references are cataloged in `bibliography/references.json`.

## Repository layout

This repository follows `SVN11X/standards@v1` (`docs` profile, `CC-BY-4.0`, `content_language: es`). See `docs/how-it-works.md` and `AGENTS.md` for conventions.
