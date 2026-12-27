# Invaria
Multi-agent orchestration with persistent topological invariants (Holonomy).

Inspired by the Hyperperplex dual-space model: explicit (S) ↔ latent (T) transitions controlled by persistent homology.

## Quick Start
```bash
pip install -r requirements.txt
python orchestrator/main.py --demo
```

## Structure
- `AGENTS.md` – Instructions for coding agents
- `agents/` – Role definitions
- `topology/` – Persistent homology & Mapper helpers
- `invariants/` – Declared system invariants
- `orchestrator/` – Core loop
- `scripts/` – Check utilities

See AGENTS.md for agent-specific guidance.
