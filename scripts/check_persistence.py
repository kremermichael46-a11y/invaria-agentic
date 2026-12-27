"""Minimal persistence check for agent trajectories / code embeddings."""
import numpy as np
from gudhi import RipsComplex

def compute_persistence(embeddings, max_dim=1):
    if len(embeddings) < 2:
        return []
    rips = RipsComplex(points=embeddings, max_edge_length=2.0)
    st = rips.create_simplex_tree(max_dimension=max_dim + 1)
    st.compute_persistence()
    return st.persistence()

def h1_survival_ratio(diagram_before, diagram_after, min_pers=0.15):
    def extract_h1(diag):
        return [(b, d) for dim, (b, d) in diag if dim == 1 and (d - b) >= min_pers]
    before = extract_h1(diagram_before)
    after = extract_h1(diagram_after)
    if not before:
        return 1.0
    return len(after) / len(before)

if __name__ == "__main__":
    # Demo
    rng = np.random.default_rng(42)
    emb = rng.normal(size=(20, 8))
    diag = compute_persistence(emb)
    print("Persistence pairs:", len(diag))
    print("Demo H1 survival (identical):", h1_survival_ratio(diag, diag))
