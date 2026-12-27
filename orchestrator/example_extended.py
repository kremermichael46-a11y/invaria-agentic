"""Extended Invaria orchestrator example with persistence gate."""
from pathlib import Path
import yaml
import numpy as np
from scripts.check_persistence import compute_persistence, h1_survival_ratio

def load_invariants():
    path = Path(__file__).parent.parent / "invariants" / "manifest.yaml"
    with open(path) as f:
        return yaml.safe_load(f)

def load_topology_config():
    path = Path(__file__).parent.parent / "topology" / "config.yaml"
    with open(path) as f:
        return yaml.safe_load(f)

class InvariaOrchestrator:
    def __init__(self):
        self.invariants = load_invariants()
        self.topo_config = load_topology_config()
        self.trajectory = []

    def embed_step(self, explicit_state: dict) -> np.ndarray:
        # Placeholder: real system would use a proper embedding model
        text = str(explicit_state)
        rng = np.random.default_rng(abs(hash(text)) % (2**32))
        return rng.normal(size=(16,))

    def run_agent_cycle(self, agent_name: str, action: dict):
        print(f"[{agent_name}] executing in S: {action.get('type', 'unknown')}")
        embedding = self.embed_step(action)
        self.trajectory.append(embedding)

        # Periodic Holonomy check
        if len(self.trajectory) >= 4 and len(self.trajectory) % 3 == 0:
            return self._check_holonomy()
        return True

    def _check_holonomy(self) -> bool:
        if len(self.trajectory) < 2:
            return True
        current = np.array(self.trajectory)
        # Compare against a slightly earlier window as "before"
        before = current[:-1]
        diag_before = compute_persistence(before)
        diag_after = compute_persistence(current)
        ratio = h1_survival_ratio(diag_before, diag_after)
        min_ratio = self.invariants["thresholds"]["h1_survival_min"]
        theta = self.invariants["theta_default"]
        print(f"  Holonomy check → H1 survival: {ratio:.2f} (min {min_ratio}, Θ={theta})")
        if ratio >= min_ratio:
            print("  ✓ Holonomy preserved – commit to S allowed")
            return True
        else:
            print("  ✗ Holonomy at risk – recommend tunnel / reflection step")
            return False

    def demo(self):
        print("=== Invaria Extended Orchestrator Demo ===")
        print(f"Loaded {len(self.invariants['critical_features'])} critical features")
        actions = [
            {"type": "plan", "goal": "maintain architecture constraints"},
            {"type": "code", "change": "add module"},
            {"type": "review", "result": "pass"},
            {"type": "refactor", "scope": "core"},
            {"type": "reflect", "note": "check invariants"},
        ]
        for i, act in enumerate(actions):
            ok = self.run_agent_cycle(f"Agent-{i%3}", act)
            if not ok:
                print("  → Triggering reflection agent (tunnel)")
        print("Demo finished.")

if __name__ == "__main__":
    InvariaOrchestrator().demo()
