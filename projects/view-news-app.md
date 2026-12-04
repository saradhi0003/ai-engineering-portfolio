# View (వ్యూ): bilingual, multi-viewpoint news

**Status:** in active development; used privately by a small circle of readers and not distributed through any public app store. Source code is private.

## Problem
Most readers see a story through one outlet's framing, and in regional languages like Telugu the coverage is often thin or a rough translation. I wanted a news product that shows what is broadly agreed, where outlets differ, and how different sides read the same story, in the reader's own language.

## What it does for readers
- Short **news cards** on current stories, in **English and Telugu**, each tracing back to its sources.
- A **multi-viewpoint** approach: the same story is presented with the range of perspectives around it, not a single take.
- **Ira (ఇరా)**, the assistant that writes the cards and answers reader questions.
- Large, easy-to-read text and read-aloud, designed for readers who are not power users.
- Available as an **Android app**, an **installable phone web app**, and a **newspaper-style web edition** for large screens.

## Approach, at a high level
- **Local-first AI:** the language-model work runs on my own hardware rather than a hosted service.
- **Original writing, with credit:** readers see an original card, a headline, a short snippet and a link to the outlet. Other outlets' articles are not republished.
- **Bilingual as a first-class goal,** not an afterthought.

## Stack (general)
Local LLMs on Apple Silicon, Postgres/Supabase, TypeScript and Node, Kotlin for Android, a progressive web app for iPhone and the web.

## Where it stands
The pipeline, phone apps and web edition work end to end. Some newer capabilities are still being validated before they are switched on for readers. I make no claims here about audience size or accuracy rates.
