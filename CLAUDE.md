# CLAUDE.md

This file provides guidance to Claude Code when working with code in this repository.

## What This Is

A **WorkBuddy Skill** for querying and analyzing Codeforces competitive programming
platform data. Unlike a typical application, this is a bundle of Markdown instructions
+ one Python script that WorkBuddy loads and executes when the skill triggers.

"Running" the skill means WorkBuddy reads `SKILL.md`, decides which API endpoint
matches the user's intent, and either calls the API via `WebFetch` (public endpoints)
or executes `scripts/cf_api.py` (authenticated endpoints requiring SHA512 signing).

## Architecture

```
SKILL.md                        # Entry point: triggers, workflow tree, API quick reference
scripts/
  cf_api.py                     # Authenticated API caller (stdlib only, SHA512 apiSig)
references/
  api_endpoints.md              # Complete documentation for all 18 API methods
  auth_guide.md                 # Codeforces auth mechanism (apiSig computation)
  domain_knowledge.md           # Competitive programming domain knowledge
assets/                         # (empty, reserved)
```

### Two-tier API Access

| Tier | Methods | Mechanism |
|------|---------|-----------|
| Public (16 methods) | blogEntry.*, contest.*, problemset.*, recentActions, system.status, user.info/rating/status/blogEntries/ratedList | WorkBuddy `WebFetch` -> `https://codeforces.com/api/{method}?{params}` |
| Authenticated (2 methods) | user.friends, group.isManager | `scripts/cf_api.py` with `--key` and `--secret` |

### Key Design Decisions

1. **No external dependencies**: `cf_api.py` uses only Python standard library
   (hashlib, urllib, json, time, random, argparse). No httpx, no requests, no mcp.
2. **Public endpoints need no code**: WorkBuddy's built-in `WebFetch` tool calls
   the API directly. The SKILL.md contains URL templates for each method.
3. **Rate limit awareness**: Codeforces API allows 1 request per 2 seconds.
   SKILL.md instructs WorkBuddy to space out batch requests.
4. **Secret safety**: API key/secret are passed as CLI arguments, never stored
   in files. The `.gitignore` excludes any `*.secret` or `*.key` files.

## Editing Conventions

- All skill content is in **Chinese** (user-facing instructions, domain knowledge);
  API parameter names and technical terms stay in English.
- When adding a new API endpoint, update **both** `SKILL.md` quick reference table
  AND `references/api_endpoints.md` detailed docs.
- The `SKILL.md` `description` frontmatter holds trigger phrases — editing it
  changes when the skill fires. Treat it as load-bearing.
- `cf_api.py` must remain stdlib-only. If a feature needs external packages,
  reconsider whether it should be a script at all (maybe WebFetch can do it).
- Rating tier boundaries and tag taxonomy in `references/domain_knowledge.md`
  are factually precise — verify against Codeforces official docs before changing.
