# Contributing

This repository is an index of public AI engineering work. Changes should keep every claim accurate to the linked project and every URL reachable signed out.

## Ways to help

- Fix a broken link
- Correct a project description so it matches that project's README
- Improve the one-pager, community files, or link checker

## Before you open a pull request

1. Keep fictional company names fictional. Do not add employer internals, customer data, phone numbers, or personal email addresses.
2. Link a demo only when the URL returns HTTP 200 signed out.
3. Do not add a public GitHub URL for a private repository.
4. Run the link checker:

```bash
python3 scripts/check_links.py
```

5. Fill in `.github/pull_request_template.md`.

## Pull request rules

- One concern per pull request when you can
- Describe what changed and how you checked the links
- Do not commit secrets

The maintainer reviews index changes against the linked repositories and live demos.
