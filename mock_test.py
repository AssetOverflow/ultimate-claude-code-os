import requests
import json
import time

URL = "http://localhost:3001/events"

def mock_event(event_type, message, **kwargs):
    event = {
        "session_id": "mock-session-123",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "event_type": event_type,
        "source_app": "test-suite",
        "message": message,
        **kwargs
    }
    requests.post(URL, json=event)

if __name__ == "__main__":
    print("Sending mock events...")
    mock_event("SessionStart", "Mock session started")
    time.sleep(1)
    mock_event("PreToolUse", "Executing bash command", tool_name="Bash", agent_id="agent-01", agent_type="builder")
    time.sleep(1)
    mock_event("PreToolUse", "Blocked destructive command", tool_name="Bash", agent_id="agent-01", agent_type="builder", blocked=True, pattern_name="rm_rf")
    time.sleep(1)
    mock_event("PostToolUse", "Command completed successfully", tool_name="Edit", agent_id="agent-01", agent_type="builder")
    time.sleep(1)
    mock_event("SessionEnd", "Mock session ended")
    print("Done.")
