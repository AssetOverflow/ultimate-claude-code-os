import os
import sys

class Orchestrator:
    """Master orchestrator for parallel branch agents."""
    
    def __init__(self):
        print("Orchestrator initialized.")

    def spawn_agent(self, spec_path):
        print(f"Spawning agent for spec: {spec_path}")
        # Logic to spawn subagents in git worktrees would go here

if __name__ == "__main__":
    orchestrator = Orchestrator()
    if len(sys.argv) > 1:
        orchestrator.spawn_agent(sys.argv[1])
    else:
        print("Usage: python3 orchestrator.py <spec_path>")
