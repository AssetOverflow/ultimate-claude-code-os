import sys
import os
import json

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.send_event import send_event

def main():
    send_event(
        event_type="Stop",
        source_app="ultimate-claude-code-setup",
        message="Agent execution stopped."
    )

if __name__ == "__main__":
    main()
