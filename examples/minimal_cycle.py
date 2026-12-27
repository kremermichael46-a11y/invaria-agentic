"""Minimal end-to-end example: simulated multi-agent cycle with Holonomy gate."""
import sys
from pathlib import Path

# Allow imports from repo root
sys.path.insert(0, str(Path(__file__).parent.parent))

from orchestrator.example_extended import InvariaOrchestrator

def main():
    print("Invaria – Minimal Multi-Agent Example")
    print("=" * 40)
    orch = InvariaOrchestrator()
    orch.demo()
    print("\nDone. In a real run this would persist trajectory embeddings")
    print("and update invariants/manifest.yaml on successful Holonomy.")

if __name__ == "__main__":
    main()
