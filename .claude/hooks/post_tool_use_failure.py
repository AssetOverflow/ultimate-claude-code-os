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

    tool_name = input_data.get("tool")
    error = input_data.get("error", "Unknown error")
    
    agent_id = os.environ.get("CLAUDE_AGENT_ID", "primary")
    agent_type = os.environ.get("CLAUDE_AGENT_TYPE", "builder")

    send_event(
        event_type="PostToolUseFailure",
        source_app="ultimate-claude-code-setup",
        tool_name=tool_name,
        agent_id=agent_id,
        agent_type=agent_type,
        message=f"Tool {tool_name} failed: {error}",
        data=input_data
    )

if __name__ == "__main__":
    main()
