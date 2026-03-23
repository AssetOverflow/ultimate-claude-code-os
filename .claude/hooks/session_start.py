import sys
import os
import json

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.send_event import send_event

def main():
    agent_id = os.environ.get("CLAUDE_AGENT_ID", "primary")
    
    send_event(
        event_type="SessionStart",
        source_app="ultimate-claude-code-setup",
        agent_id=agent_id,
        agent_type="primary",
        message="Claude Code session started."
    )

if __name__ == "__main__":
    main()
