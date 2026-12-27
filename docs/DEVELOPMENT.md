# Development Guide

## Local Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Examples
```bash
python orchestrator/main.py
python orchestrator/example_extended.py
python examples/minimal_cycle.py
python scripts/check_persistence.py
```

## Adding a New Invariant
1. Prototype it in `invariants/extended.yaml`
2. Observe it across several agent cycles
3. Promote to `invariants/manifest.yaml` when stable
4. Update AGENTS.md if the role responsibilities change

## Holonomy Workflow (recommended)
1. Agent proposes change in S
2. Trajectory embedding is appended
3. Persistence check runs
4. If H1 survival ≥ threshold → commit
5. Else → reflection / tunnel step and retry
