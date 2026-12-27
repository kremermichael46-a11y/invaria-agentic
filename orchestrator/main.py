"""Invaria orchestrator – minimal skeleton."""
from pathlib import Path
import yaml

def load_invariants():
    path = Path(__file__).parent.parent / "invariants" / "manifest.yaml"
    with open(path) as f:
        return yaml.safe_load(f)

def run_demo():
    inv = load_invariants()
    print("Invaria Orchestrator Demo")
    print(f"Default Θ: {inv['theta_default']}")
    print(f"Critical features: {len(inv['critical_features'])}")
    print("→ In a full run, agents would now cycle with persistence checks.")

if __name__ == "__main__":
    run_demo()
