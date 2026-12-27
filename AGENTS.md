# AGENTS.md – Invaria Multi-Agent Coding Setup

## Overview
Invaria is a multi-agent orchestration platform that uses topological invariants (Persistent Homology & Mapper) to maintain residual Holonomy across agent cycles.  
Agents operate in dual spaces:
- **S**: Explicit artifacts (code, plans, tool outputs)
- **T**: Latent trajectory embeddings + persistent features

This file instructs coding agents (Grok Build, Cursor, etc.) how to work inside this repository.

## Core Principles
1. Every significant change must preserve or explicitly update declared Holonomy invariants.
2. Prefer tunnel transitions (latent updates) for complex multi-step work.
3. Θ (truth/confidence) gates commits: only high-Θ results with surviving persistent features are merged.
4. Document topological impact in PRs.

## Agent Roles
- **Planner**: Maintains high-level invariants and goal embeddings.
- **Coder**: Implements changes in S, proposes latent updates.
- **Reviewer**: Runs persistence checks on trajectory diffs.
- **Architect**: Owns the Mapper graph and long-term Holonomy classes.
- **Reflection**: Handles singularity steps (det P_S → 0) and recovery.

## Required Checks Before Commit
- Run `python scripts/check_persistence.py` on changed modules.
- Ensure H1 survival ratio ≥ 0.85 for critical invariants (or justify).
- Update `invariants/manifest.yaml` if new persistent classes are introduced.

## File Layout Conventions
- `agents/` – Role-specific prompts and tool definitions
- `topology/` – Persistence & Mapper utilities
- `invariants/` – Declared Holonomy targets
- `orchestrator/` – Main loop
- `examples/` – Minimal working agent cycles

## Grok Build / Cursor Integration
Point the coding agent at this repo.  
Primary entry: `orchestrator/main.py`  
Use the invariants and topology modules as the source of truth for “is this change safe?”.

## Holonomy Contract
A change is Holonomy-preserving if the Bottleneck distance between before/after persistence diagrams of the affected trajectory stays below the threshold defined in `topology/config.yaml`.
