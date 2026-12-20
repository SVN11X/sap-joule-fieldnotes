# sap-joule-fieldnotes

Study fieldnotes and seven modular PowerPoint study decks (in Spanish with official SAP English terminology) for the **SAP Certified - Joule Studio Developer (`C_JSD`)** scenario-based certification exam.

## Exam overview and critical rules

- **Campaign deadlines:** Claim the free voucher by **December 31, 2026** (the **Activate** button on the [campaign page](https://learning.sap.com/joule-studio-certification)) and complete the exam by **January 31, 2027**. The campaign page confirms this under "More time to get certified", although one older FAQ answer still says December 31, 2026. Do not leave it for the last days.
- **One free attempt:** A failed campaign attempt is consumed. There is no free retake. The general scenario-based FAQ says a learner who fails with time left on the clock can retake at once within the same attempt. The campaign FAQ does not mention this, so confirm it with SAP support before relying on it. You cannot sign up for the campaign again. From **January 1, 2027**, the exam moves to the commercial portfolio, where you can buy an attempt or use an SAP Learning Hub subscription, and the failed campaign attempt does not count toward the commercial attempt limit. The general scenario-based rule allows up to four attempts in 12 months, 24 hours apart, and a one-year wait after the fourth failure.
- **After passing:** The digital badge and certificate appear in the **Certification** section of your SAP Learning profile. The certification stays valid after the campaign and follows the standard Stay Certified rules once the exam joins the commercial portfolio.
- **What the exam covers:** The official SAP Learning announcement names four areas: intent-based development, building and extending AI agents, grounding agents in SAP business context, and deployment and lifecycle management.
- **Two activities to pass:** The Practice System exercises and the scenario-based exam. No confirmation email is sent after sign-up, and no personal BTP subaccount is needed.
- **SAP Universal ID prerequisite:** Associate **two different email addresses** with your SAP Universal ID before registering.
- **24-hour clock rule:** The 24-hour timer starts when you enroll in the **Practice System** (not when claiming the voucher) and covers both hands-on exercises **and** the 2-hour live exam. Study all theory before opening the Practice System. Once the 24 hours expire, you can no longer take the exam.
- **Start on a weekday:** Open the Practice System from Monday to Wednesday. SAP Learning support answers cases Monday to Friday. When the Agent Catalog failed from December 11 to 14, 2026, learners who were on a weekend waited about two days for an answer (SAP Learning Q&A thread).
- **Practice System first:** SAP names skipping the practice exercises or the exam guidance as the most common reason learners fail. The exercise blueprints in these decks are community-reported examples, and the task instructions in the Practice System always take precedence.
- **Do not deploy unless the task asks:** Two learners who passed report that the exam runs your agent with mock data. Build, test with mock data and stop there. One of them deployed anyway and lost hours on IAS permission errors that the exam does not measure.
- **Plan B in the Practice System:** In December 2026, Task 3 asked learners to extend the Financial Closing Assistant from the Agent Catalog. If the catalog shows *Failed to load agents*, the Develop icon is missing or the roleplay does not load, raise a support case at once. Module 06 lists the community workaround and its limits.
- **Roleplay format:** 2 hours, 60 % passing score. An AI avatar, available in **Spanish** and many other languages, asks you to show the agents you built and answer questions about them, sharing your screen with the **Share your screen** button. A non-AI alternative is a recorded video in English only, reviewed by people within up to 20 business days. The video is an `.mp4` under 1,000 MB with screen and audio, recorded with Shift + Command + 5 on a Mac or Microsoft Clipchamp on Windows, and exported again at 720p if it is too large. SAP does not publish a question count. One learner reported **3 blocks of 8 questions**: Practice Exercise 1, Practice Exercise 2, and conceptual questions on **SAP Business AI** and **SAP Autonomous Enterprise**. Another reported **20 questions**: about 15 on the two builds and about 5 on SAP Business AI Platform skills such as SAP AI Core services and SAP AI Agent Hub. Both agree that most questions are about what you built.
- **Exam day:** Select **Save and view analysis** to see your score before you submit. The AI scores the meaning of each answer, and every exam objective gets a score from 1 (Insufficient) to 5 (Excellent). The pause button freezes the avatar but not the countdown. The microphone is required and the camera is optional. A company network can block the roleplay: use another network or ask IT to allow `*.yoodli.ai` and `storage.googleapis.com`. If the avatar shows the wrong language, fully restart the browser, set English as the top preferred browser language and clear the cache. The official video on the FAQ page adds that the exam is not proctored and is open-book (SAP Help Portal and SAP Joule for Consultants are allowed), that you can say "let me start again" to rephrase, and that the AI ends the simulation on its own once every question is answered. Learners who passed add three habits: ask clarifying questions when the intent or requirements are vague, open the item on screen before you explain it, and keep one language for the whole session.
- **Official course:** The learning journey *Developing with Joule Studio* has three steps: the course **AIJ200** *Introducing Joule Studio* (4 units, 7 lessons, 1 h 16 min), the practice system *Hands-on Practice for Joule Studio Developer*, and the exam. The course is free, also available [in Spanish](https://learning.sap.com/courses/introducing-joule-studio-es), and its four unit quizzes are public.

## Study modules (`content/`)

Short on time, or need a short route for learners with attention deficit? Open module 07 first, an express review of about 25 minutes that ends with a one-page cheat sheet, and open it again the day before the exam.

For the full route, start with the plain-language companion guide `content/00-guia-completa-desde-cero.md` (zero prior SAP knowledge assumed), then open each interactive presentation in PowerPoint Slide Show mode (`F5`) to use click-by-click reveals, real code/JSON walkthroughs, active 2-minute breaks, and quizzes:

| Module | Source spec (`content/`) | Compiled deck (`decks/`) | Slides | Focus |
| :--- | :--- | :--- | :---: | :--- |
| 00 | `content/00-guia-completa-desde-cero.md` | Written fieldbook | N/A | Zero-jargon dictionary, verified 2023-2026 timeline, 6-step flow, 5 mock tests, logs, and C-A-G oral scripts |
| 01 | `content/01-exam-route-and-business-ai.json` | `decks/01_Ruta_Examen_C_JSD_y_SAP_Business_AI.pptx` | 36 | SAP/ERP/Cloud/API/JSON from zero, 2023-2026 history, Maria's Invoice #90412 case, official Business AI Platform pillars (also named Build, Contextualize & Reason, Govern in the official diagram) and trusted agent principles, Build with Context, Build Your Way and Build with Confidence, official Unit 1 quiz, Joule Assistants vs. Agents, AI Core/Launchpad, Knowledge Graph, 24 h and 3x8 exam rules |
| 02 | `content/02-joule-studio-and-ibd.json` | `decks/02_Joule_Studio_e_Intent_Based_Development.pptx` | 34 | Joule Studio UI (Solution Progress, Draft, Preview with Mock Data), 6 official IBD stages (Code or Solution), Quick Create (Fast track) vs. Iterative Track, PRD & Spec bug hunt, official Testing panel, agent evaluations and memory, testing ladder (Testing, Preview, Sandbox, Try, Joule), official Unit 2 and Unit 3 quiz questions |
| 03 | `content/03-custom-agents-guardrails-testing.json` | `decks/03_Agentes_IA_Personalizados_Guardrails_y_Testing.pptx` | 23 | 5-piece agent anatomy, chunking/vectors, 6-block prompt, prompt-injection lab, 5 mock tests, logs detective, Exercise 1 blueprint, ZIP fallback |
| 04 | `content/04-lob-extensions-mcp-hooks.json` | `decks/04_Extension_Agentes_SAP_LoB_MCP_y_Hooks.pptx` | 30 | Extend vs. build duel, Agent Catalog & Clean Core Exercise 2 blueprint (`Critical`/`Urgent`/`Flag`), official extension walkthrough (Agent Catalog, Intent Statement, `solution.yaml`, Develop and Manage), the real `solution.yaml` line by line, MCP (2024), A2A (2025), Hooks, GA extension limits (Instructions only), official extension points quiz |
| 05 | `content/05-n8n-workflows-and-governance.json` | `decks/05_Orquestacion_n8n_Workflows_y_Gobernanza_GRC.pptx` | 27 | SAP + n8n (TechEd 2025 and May 12, 2026), official n8n Idea Board walkthrough, official flow from Create n8n Workflow to Deploy Now, the official 7-node canvas, n8n mockup & real Webhook payload, SAP AI Agent Hub airport-tower model, SAP, developer and business owner roles, live Data Masking example, permissions |
| 06 | `content/06-avatar-defense-simulator.json` | `decks/06_Simulador_Defensa_Avatar_IA_y_Cheat_Sheet.pptx` | 29 | Technical Readiness Checklist, how the exam starts (Activity box), open-book rule, Share your screen, non-AI video recording, wrong-language fix, 24 h schedule, after the exam (badge, certificate and plan B), 4 browser tabs, common testing failures, Practice System plan B, C-A-G formula, weak vs. winning answer duel, 15 spoken practice questions, exam-day rules (Save and view analysis, pause, scoring), 7-day plan |
| 07 | `content/07-express-review-and-cheat-sheet.json` | `decks/07_Repaso_Expres_y_Hoja_de_1_Pagina.pptx` | 20 | 25-minute express review for learners with attention deficit: exam rules and deadlines, exam-day rules, Practice System tasks, 6 official IBD stages, Quick Create vs. Iterative Track, Instructions/Tools/Hooks, MCP vs. A2A vs. n8n, C-A-G, one-page cheat sheet |

## Build and verify

All presentations are compiled with the sibling **SAP Horizon Executive 2026** design system (`sap_pptx_template`, configurable via `SAP_PPTX_TEMPLATE_DIR`) and audited with `ux_lint.py` at zero errors and zero warnings:

```powershell
python scripts/render_all.py
```

The compiled decks live in `decks/` and are versioned, because GitHub Actions cannot reach the sibling template to build them. A change to any `content/0*.json` file must run this command and commit the regenerated `.pptx` in the same pull request.

## References and citation style

Citations follow **APA** style. All official SAP Learning, SAP Help Portal, SAP Developer Center, and SAP Community references are cataloged in `bibliography/references.json`. Third-party images and icons inside the decks are credited in `docs/credits.md`.

## Repository layout

This repository follows `SVN11X/standards@v1` (`docs` profile, `CC-BY-4.0`, `content_language: es`). See `docs/how-it-works.md` and `AGENTS.md` for conventions.
