# VMD: farm management for a dairy

**Status:** built and iterated on; public repository: [saradhi0003/VMD](https://github.com/saradhi0003/VMD).

## Problem
Day-to-day dairy records (milk production, herd health, feed, sales, expenses) often live in notebooks and chat messages, which makes them hard to review and easy to lose.

## What it does
- An **owner workspace** for a clear view of production, herd, money and reminders.
- A **worker workspace** with large, simple controls for logging tasks in the shed.
- A **daily AI farm check** that reads the day's records and flags what needs attention.
- **Invite-only accounts with mandatory multi-factor sign-in.**
- Installable on phones.

## Stack (general)
Next.js and TypeScript, Supabase (Postgres with row-level security), durable background jobs, an LLM provider, deployed on Vercel.

## Where it stands
Working application for a real working dairy. See the repository for details.
