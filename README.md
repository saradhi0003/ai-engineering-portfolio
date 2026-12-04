# AI engineering portfolio

I'm Raghu Ramaraju. This repository is a set of short, high-level one-pagers on AI and software projects I build on my own time. The code for most of them lives in private repositories, so each page covers the problem, what the project does, the stack at a general level, and its honest status. It deliberately leaves out code, internal design, credentials, data and private infrastructure details.

Day to day I work as a Salesforce architect with about ten years of experience (since October 2016). These projects are where I explore local-first AI, agent workflows, grounding and verification, and human oversight of AI systems. I build them with AI coding tools (Claude, Grok, Cursor) under written engineering rules, and I run my own agents locally.

## Projects

| Project | One-line summary |
|---|---|
| [View (వ్యూ): bilingual, multi-viewpoint news](projects/view-news-app.md) | Telugu and English news cards that show the range of viewpoints on a story, written by the assistant Ira, with local-first AI. |
| [View: keeping AI-written news trustworthy](projects/view-trust-and-quality.md) | How claims are tied to sources, checked before publishing, and measured against reference stories. |
| [View: a team of AI agents with human oversight](projects/view-multi-agent-workflow.md) | Specialised AI roles, shadow-mode rollout, and a person in the release loop. |
| [Edge agent control plane](projects/edge-agent-control-plane.md) | A prototype governance layer for AI agents running on local hardware, with MCP support. |
| [VMD: farm management for a dairy](projects/vmd-dairy-farm-app.md) | Owner and worker apps for a dairy, with invite-only accounts and a daily AI farm check. |
| [RX (Recruiter X): AI-assisted recruiting CRM](projects/rx-recruiter-x.md) | A recruiting CRM with AI assistance, a multi-provider LLM layer and video calls with transcripts. |

## Public repositories

- [VMD](https://github.com/saradhi0003/VMD): dairy-farm management web app.
- [RX](https://github.com/saradhi0003/RX): Recruiter X, an AI-assisted recruiting CRM.

## Themes across the projects

- **Model proposes, code verifies.** Deterministic checks sit behind model output that matters.
- **Local first, consent for anything else.** Local models by default; cloud use is opt-in and narrow.
- **Shadow before live, off by default, human approval for anything irreversible.**
- **Honest status.** Each page says what is built, what is a prototype and what is still a gap.

## About these pages

These are overviews, not design documents. They contain no metrics I could not verify, and they describe prototypes as prototypes. Internal architecture, prompts, rules, thresholds and deployment details are intentionally not published.
