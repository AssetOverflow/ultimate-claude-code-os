import sys
import os
import json

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.send_event import send_event

def main():
    try:
        input_data = json.load(sys.stdin)
    except EOFError:
        return

    name = input_data.get("name")
    
    send_event(
        event_type="SubagentStart",
        source_app="ultimate-claude-code-setup",
        agent_id=name,
        agent_type="sub-agent",
        message=f"Sub-agent '{name}' started.",
        data=input_data
    )

if __name__ == "__main__":
    main()
