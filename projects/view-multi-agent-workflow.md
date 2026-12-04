# View: a team of AI agents with human oversight

**Status:** partly live, partly running in observe-only ("shadow") mode. Source code is private.

## Problem
One model writing one summary tends to flatten a story. A news product that wants several viewpoints benefits from several specialised roles, but only if their work stays checkable and a person stays in charge.

## What it does
- Splits the work of producing a card across **specialised AI roles** instead of one general prompt.
- Keeps their output **reviewable**: what was claimed, and where it came from, stays visible.
- Runs new agent behaviour in **shadow mode** first, so it can be compared with the current behaviour before it is allowed to affect readers.
- Keeps **a person in the release loop**: capabilities are enabled deliberately, one at a time, with a way to roll back.

## Beyond the product
The same discipline applies to how I build it: AI coding assistants (Claude, Grok, Cursor) work under written engineering rules, with tests and review before anything merges.

## Stack (general)
Local LLMs on Apple Silicon, TypeScript, Postgres/Supabase, automated tests and CI.

## Where it stands
Active work. Role definitions, prompts and routing are intentionally not published.
