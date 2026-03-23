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

    message = input_data.get("message", "")
    
    send_event(
        event_type="PermissionRequest",
        source_app="ultimate-claude-code-setup",
        message=f"Permission Requested: {message}",
        ask=True,
        data=input_data
    )

if __name__ == "__main__":
    main()
