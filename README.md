# AI engineering portfolio

One index of Raghu Ramaraju's public AI engineering work, with a live demo wherever one is published.

[![CI](https://img.shields.io/badge/CI-link%20check-blue)](https://github.com/saradhi0003/ai-engineering-portfolio/actions)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Live index](https://img.shields.io/badge/live%20index-GitHub-0d1730)](https://github.com/saradhi0003/ai-engineering-portfolio)

Live index: [https://github.com/saradhi0003/ai-engineering-portfolio](https://github.com/saradhi0003/ai-engineering-portfolio)

<!-- walkthrough: pending real-app recording -->

[![One-page overview](docs/one-pager.png)](docs/one-pager.png)

- Website: [https://raghuramaraju.com](https://raghuramaraju.com)
- GitHub: [https://github.com/saradhi0003](https://github.com/saradhi0003)
- One-pager: [docs/ONE-PAGER.md](docs/ONE-PAGER.md)

Python, TypeScript, and cloud work shown here is personal. Employer Python and AWS work was proof-of-concept only.

## The idea / problem

Public project pages scatter across many repositories. A reader needs one place that says what each project shows, whether the code is public, and whether a demo is live. This repository is that index. It links public code, published demos, private-code demos, and public-safe showcases. It does not host the applications themselves.

## Architecture

```mermaid
flowchart LR
  visitor[Visitor] --> index[README index]
  index --> publicRepos[Public GitHub repositories]
  index --> liveDemos[Published live demos]
  index --> privateDemos[Private-code demos]
  index --> showcases[Public-safe showcases]
  ci[GitHub Actions link check] --> index
  publicRepos --> projectReadme[Project README, tests, and setup]
  liveDemos --> hostedApp[Hosted demo]
```

This repository holds Markdown, the one-page overview, community files, and a link checker. Each linked project keeps its own code, tests, and setup. Demo cells use a published URL only after that URL returns HTTP 200 signed out.

## Features

- Public repositories with a one-line description and a demo cell
- Live demo links for published apps
- Private-code entries that show a demo or "coming soon" and omit the private repository URL
- Five public-safe showcases plus the MindReplica public snapshot
- Honest labels: prototypes stay labelled as prototypes; fictional companies stay named as fictional
- Link-check CI on push and pull request

## Projects

### Public repositories

| Project | What it shows | Repo | Demo |
|---|---|---|---|
| view-agentic-adsales | Fictional ad-sales company on CPQ, Revenue Cloud, Data 360 and Agentforce, with a Python MCP server and guardrails in code. Personal learning build. | [Repo](https://github.com/saradhi0003/view-agentic-adsales) | [Demo](https://view-adsales.apps.grok.bot) |
| rules-first-agentforce | Rules First, Then Reasoning: an Agentforce quote desk for fictional Northline Industrial Supply. Flow, Apex, and validation rules make every discount decision. | [Repo](https://github.com/saradhi0003/rules-first-agentforce) | [Demo](https://quote-desk-dbf4.apps.grok.bot) |
| data360-ingestion-connector | Data 360 Ingestion API reference for fictional Harbor & Pine Media: schema validation, retries, idempotency, dead-letter file, and a local mock. | [Repo](https://github.com/saradhi0003/data360-ingestion-connector) | [Demo](https://harbor-pine-ingest.apps.grok.bot) |
| salesforce-mcp-oauth-evals | Read-only Salesforce MCP server with OAuth PKCE, object and field allowlists, PII masking, and a CI eval suite. Mocked Salesforce API. | [Repo](https://github.com/saradhi0003/salesforce-mcp-oauth-evals) | [Demo](https://northline-evals.apps.grok.bot) |
| revenue-pricing-rules-engine | CPQ-style pricing rules in Apex and TypeScript for the fictional Cedarline Commerce catalog, with shared golden test cases. | [Repo](https://github.com/saradhi0003/revenue-pricing-rules-engine) | [Demo](https://price-desk.apps.grok.bot) |
| slack-skill-vs-agent | Slack Bolt bot for fictional Lumen & Co. Lookups stay on a skill path; multi-step work escalates to an agent. Stub mode, synthetic CRM. | [Repo](https://github.com/saradhi0003/slack-skill-vs-agent) | [Demo](https://lumen-desk-49bc.apps.grok.bot) |
| VMD | Dairy farm management for Vayumukhi Dairy: Next.js 15, Supabase row-level security, mobile apps. | [Repo](https://github.com/saradhi0003/VMD) | [Demo](https://vmd-nu.vercel.app) |
| agent-eval-harness | Pre-deploy evals: Data 360 lineage blast radius, adversarial/PII security checks, golden-trace regression gate. Deterministic Python eval and CI gate. | [Repo](https://github.com/saradhi0003/agent-eval-harness) | Local sample report in the repo |
| mcp-tool-gateway | Python tool-governance prototype: policy tiers, PII redaction, saga idempotency and redacted JSONL traces. | [Repo](https://github.com/saradhi0003/mcp-tool-gateway) | Offline CLI demo in the repo |
| agent-observability-dashboard | Harborlight: Next.js dashboard for agent traces, sessions, latency, cost, and eval pass rates. Synthetic Northline Harbor traces. | [Repo](https://github.com/saradhi0003/agent-observability-dashboard) | Demo coming soon |
| mindreplica-public | Prototype voice-first companion app, public snapshot: memories, persona dashboard, voice chat. | [Repo](https://github.com/saradhi0003/mindreplica-public) | Run locally from the repo |

### Private code

| Project | What it shows | Code | Demo |
|---|---|---|---|
| RX | AI-assisted recruiting CRM: React, Supabase Edge Functions, multi-provider LLM layer. | Private code | [Demo](https://rx-self.vercel.app) |
| View (వ్యూ) | Bilingual English/Telugu news app with an in-app assistant and story timelines. | Private code | Demo coming soon |
| PsychNotes | Clinical note-writing assistant. Demo uses fictional cases and is not for clinical use. | Private code | Demo coming soon |

### Showcases

Public-safe snapshots that run on sample data.

| Project | What it shows | Repo |
|---|---|---|
| fintracker-showcase | Personal finance tracker demo: cash flow, category review, and a rule-based coach on synthetic data. | [Repo](https://github.com/saradhi0003/fintracker-showcase) |
| stillwater-signals-showcase | Trading-signal explorer with explainable checks and paper-only replay on synthetic bars. | [Repo](https://github.com/saradhi0003/stillwater-signals-showcase) |
| jobsearch-showcase | Job pipeline board with a scored feed and filter reasons, using fictional postings. | [Repo](https://github.com/saradhi0003/jobsearch-showcase) |
| claritypsych-showcase | Patient, clinician, and operations views for a care-navigation prototype. Fictional cases only; not for clinical use. | [Repo](https://github.com/saradhi0003/claritypsych-showcase) |
| edge-agent-control-plane-showcase | Local agent runtime: scheduler, adapters, audit log, REST and MCP APIs. Offline demo mode. | [Repo](https://github.com/saradhi0003/edge-agent-control-plane-showcase) |

## Quickstart

This repository is a Markdown index. Clone it and open the README, or run the same link check that CI runs.

```bash
git clone https://github.com/saradhi0003/ai-engineering-portfolio.git
cd ai-engineering-portfolio
python3 scripts/check_links.py
```

Python 3.12 is enough. The checker uses the standard library only.

To read a project, open its repository from the tables above and follow that project's README.

## Tech stack

- Markdown index and community files
- Mermaid diagram in this README
- PNG and HTML one-page overview in `docs/`
- Python 3 standard-library link checker
- GitHub Actions

The linked projects use Python, TypeScript, Salesforce DX, Apex, Next.js, React, Slack Bolt, MCP, and related tools. Each project README lists its own stack.

## Testing

```bash
python3 scripts/check_links.py
```

GitHub Actions (`.github/workflows/ci.yml`) runs that checker on every push and pull request. The checker fails if a relative file is missing, if an HTTP(S) link does not return 200 signed out, or if a placeholder demo cell remains.

There is no application test suite in this repository. Tests live in the linked project repositories.

## Security & privacy note

This index and the linked demos use sample or synthetic data, fictional companies, and public URLs only. Do not paste secrets, org IDs, customer records, phone numbers, or personal email addresses into issues or pull requests. Report a vulnerability through [SECURITY.md](SECURITY.md).

## Roadmap

- Record a walkthrough of the live index and published demos
- Refresh `docs/one-pager.html` and `docs/one-pager.png` so the visual one-pager matches the published demo links
- Add a lasting public demo for Harborlight when one is published
- Add View and PsychNotes demos when those private-code products publish one
- Keep the link checker green as demo URLs change

## One-pager

- Markdown: [docs/ONE-PAGER.md](docs/ONE-PAGER.md)
- Visual overview: [docs/one-pager.png](docs/one-pager.png)
- HTML source: [docs/one-pager.html](docs/one-pager.html)

## License

[MIT](LICENSE)
