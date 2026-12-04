# View: keeping AI-written news trustworthy

**Status:** built and in use inside the View project; continuously being tightened. Source code is private.

## Problem
A language model can write a fluent news card that is wrong. For a news product, a fluent error is worse than no card, so quality has to be engineered rather than hoped for.

## What it does
- Every claim on a card is tied back to the source material it came from.
- Automated checks run on the output before anything reaches a reader. Anything that fails is repaired or held back instead of published.
- Quality is measured against a fixed set of reference stories so changes can be compared over time, rather than judged by feel.
- Telugu output is held to its own quality bar so a weak translation does not slip through as "bilingual".
- An owner-only dashboard shows how the system is running, and new capabilities ship **switched off** until I turn them on.

## Principles
- **The model proposes; code and a person decide.**
- **Shadow before live:** new behaviour runs quietly alongside the old before it affects readers.
- **Human approval for anything irreversible or reader-visible.**
- **Honest status:** each capability is labelled as built, experimental or still a gap.

## Stack (general)
TypeScript, Postgres/Supabase, local LLMs, automated test suites and CI.

## Where it stands
Working and evolving. Specific thresholds, rules and measurements are intentionally not published.
