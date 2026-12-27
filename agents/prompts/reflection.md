# Example: how a Reflection agent might recover Holonomy

When the persistence gate fails:

1. Enter tunnel (reduce explicit projection)
2. Re-embed recent trajectory with higher weight on goal invariants
3. Propose a corrective action that restores the missing persistent cycle
4. Re-run check
5. Only then write back to S

This file is a prompt stub – real agents should follow the roles in agents/roles.yaml.
