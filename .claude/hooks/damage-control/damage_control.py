import sys
import os
import json
import re
import yaml

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.send_event import send_event

def load_patterns():
    with open(os.path.join(os.path.dirname(__file__), "patterns.yaml"), "r") as f:
        return yaml.safe_load(f)

def check_safety(tool, args):
    patterns = load_patterns()
    blocked = False
    ask = False
    message = "Allowed"
    pattern_name = None

    if tool == "Bash":
        cmd = args.get("command", "")
        for p in patterns.get("destructivePatterns", []):
            if re.search(p["regex"], cmd, re.IGNORECASE):
                pattern_name = p["name"]
                message = p["message"]
                if p["action"] == "block":
                    blocked = True
                elif p["action"] == "ask":
                    ask = True
                break
    
    # Path checking (simplified)
    path = args.get("path", "")
    if path:
        if any(p in path for p in patterns.get("zeroAccessPaths", [])):
            blocked = True
            message = f"Access to {path} is prohibited (zeroAccess)."
            pattern_name = "zeroAccess"
        elif any(p in path for p in patterns.get("noDeletePaths", [])) and "delete" in tool.lower():
            blocked = True
            message = f"Deletion of {path} is prohibited (noDelete)."
            pattern_name = "noDelete"

    return blocked, ask, message, pattern_name

def main():
    try:
        input_data = json.load(sys.stdin)
    except EOFError:
        return

    tool_name = input_data.get("tool")
    arguments = input_data.get("arguments", {})
    
    agent_id = os.environ.get("CLAUDE_AGENT_ID", "primary")
    agent_type = os.environ.get("CLAUDE_AGENT_TYPE", "builder")
    
    blocked, ask, message, pattern_name = check_safety(tool_name, arguments)

    send_event(
        event_type="PreToolUse",
        source_app="ultimate-claude-code-setup",
        tool_name=tool_name,
        agent_id=agent_id,
        agent_type=agent_type,
        message=message,
        blocked=blocked,
        ask=ask,
        pattern_name=pattern_name,
        data=input_data
    )

    if blocked:
        print(json.dumps({"continue": False, "reason": message}))
        sys.exit(0)
    
    if ask:
        print(json.dumps({"continue": "ask", "reason": message}))
        sys.exit(0)

    print(json.dumps({"continue": True}))

if __name__ == "__main__":
    main()
