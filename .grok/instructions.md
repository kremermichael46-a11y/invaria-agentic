# Grok Build / Agent Configuration for Invaria

## Primary Instructions
- Always load AGENTS.md and .cursorrules first.
- Treat invariants/manifest.yaml + invariants/extended.yaml as the Holonomy contract.
- Before large changes, sketch the expected effect on persistent features.

## Suggested Tools / Capabilities
- File read/write within the repo
- Run python scripts/check_persistence.py
- Run orchestrator examples

## Output Preferences
- Explicitly state Holonomy impact ("preserved", "at risk", "new invariant proposed").
- Prefer small, reviewable commits that keep H1 survival high.
