import sys
import os
import json

# Add current hook directory to sys.path to allow importing utils
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.send_event import send_event

def main():
    if len(sys.argv) < 2:
        return

    prompt = sys.argv[1]
    
    # Extract agent and spec if embedded in prompt (advanced pattern)
    agent_id = os.environ.get("CLAUDE_AGENT_ID", "primary")
    spec_id = os.environ.get("CLAUDE_ACTIVE_SPEC", None)

    send_event(
        event_type="UserPromptSubmit",
        source_app="ultimate-claude-code-setup",
        message=f"Prompt: {prompt[:100]}...",
        agent_id=agent_id,
        agent_type="primary",
        spec_id=spec_id,
        data={"prompt": prompt}
    )

    # Basic safety check
    if "rm -rf /" in prompt:
        print("Blocked: Destructive prompt detected.")
        sys.exit(1)

if __name__ == "__main__":
    main()
