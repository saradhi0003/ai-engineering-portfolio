# Edge agent control plane

**Status:** working prototype with an automated test suite; performance has not been benchmarked yet. Source code is private.

## Problem
Running AI agents on local and edge hardware raises questions that inference engines do not answer: how to share limited device resources, how to manage updates to the models agents rely on, and how to prove afterwards what happened.

## What it does
- A **governance layer above existing local model runtimes**, not a new inference engine.
- **Resource-aware scheduling:** decisions adapt to what the device can handle at the moment.
- A **managed lifecycle for model adapters,** so changes are controlled rather than ad hoc.
- **Audit logging** designed so a record of what ran can be trusted afterwards.
- Exposes its capabilities to AI agents through **MCP**, plus a REST API, a command-line tool and a small operator console.

## Stack (general)
Python, FastAPI, MCP, local model runtimes, Docker.

## Where it stands
A prototype that demonstrates the idea end to end. It is not hardened for exposure beyond a single trusted machine. Internals are intentionally not published.
