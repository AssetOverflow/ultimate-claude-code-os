# PROJECT GOTCHAS

## Hard-Learned Failure Modes
1. **Never skip /prime**: Forgetting to prime context leads to hallucinations regarding dependencies and architecture.
2. **Spec Drift**: Implementing features without updating the spec leads to documentation rot.
3. **Hook Loops**: Be careful with `stop.py` logic to avoid infinite loops when agents trigger hooks.

## Recovery Notes
- If an agent enters a loop, terminate the process and check `logs/` for telemetry.
