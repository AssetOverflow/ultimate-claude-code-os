import sys
import os
import json

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.send_event import send_event

def main():
    # PreToolUse receives JSON on stdin
    try:
        input_data = json.load(sys.stdin)
    except EOFError:
        return

    tool_name = input_data.get("tool")
    arguments = input_data.get("arguments", {})
    
    agent_id = os.environ.get("CLAUDE_AGENT_ID", "primary")
    agent_type = os.environ.get("CLAUDE_AGENT_TYPE", "builder")
    spec_id = os.environ.get("CLAUDE_ACTIVE_SPEC")

    # Damage Control logic (simplified for now, full integration later)
    blocked = False
    message = f"Executing {tool_name}"
    
    if tool_name == "Bash" and "rm -rf" in arguments.get("command", ""):
        blocked = True
        message = "Blocked: Potential destructive command."

    send_event(
        event_type="PreToolUse",
        source_app="ultimate-claude-code-setup",
        tool_name=tool_name,
        agent_id=agent_id,
        agent_type=agent_type,
        spec_id=spec_id,
        message=message,
        blocked=blocked,
        data=input_data
    )

    if blocked:
        print(json.dumps({"continue": False, "reason": message}))
        sys.exit(0) # Exit 0 but with continue: False as per docs
    
    print(json.dumps({"continue": True}))

if __name__ == "__main__":
    main()
