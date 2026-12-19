# Glossary

The shared language of this project. Use these terms exactly, in code and in conversation. The second column holds the word the owner uses, so a request in another language maps to the right term.

| Term | Owner's word | Means here | Does not mean |
|------|--------------|------------|---------------|
| C_JSD | examen Joule Studio | SAP Certified - Joule Studio Developer scenario-based assessment (24 h window + 2 h live AI avatar roleplay). | Traditional multiple-choice SAP exam. |
| Intent-Based Development | flujo IBD | The six official Joule Studio stages named by SAP Learning: Business Intent, PRD, Specification, Solution, Testing, and Deployment. | Unreviewed prompt-only generation without technical contract. |
| Guardrails | guardrails / límites | Explicit rules in PRD, Specification, and system prompt enforcing scope, read-only boundaries, and failsafes. | Informal reminders without runtime or Hook enforcement. |
| MCP | protocolo MCP | Model Context Protocol exposing OData/REST APIs or subagents as bounded tools via BTP Destinations. | Direct hardcoded API calls inside prompts. |
| A2A | protocolo A2A | Open Agent-to-Agent protocol enabling interoperability across SAP and third-party agents. | Tool-level API invocation (that is MCP). |
| Hook | hook pre/post | Deterministic pre- or post-execution logic (for example creating a SAP Task Center escalation on exceptions). | LLM-chosen optional tool call. |
| SAP AI Agent Hub | hub de agentes | Central governance catalog for tracking agents, Responsible Owners, and risk-based production approval. | Individual sandbox testing screen. |
| Human-in-the-Loop | supervisión humana | Mandatory human approval gate (for example via SAP Task Center Node) before high-risk actions execute. | Fully autonomous write operations. |
