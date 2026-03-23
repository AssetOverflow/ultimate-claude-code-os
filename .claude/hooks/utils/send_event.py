# /// script
# dependencies = ["requests"]
# ///
import sys
import json
import time
import requests
import os

# Observability endpoint for the Bun server
OBS_ENDPOINT = os.environ.get("CLAUDE_OBS_ENDPOINT", "http://localhost:3001/events")

def send_event(event_type, source_app, data=None, agent_id=None, agent_type=None, 
               spec_id=None, plan_id=None, tool_name=None, path=None, message=None,
               blocked=False, ask=False, pattern_name=None, path_class=None):
    
    event = {
        "session_id": os.environ.get("CLAUDE_SESSION_ID", "local-session"),
        "timestamp": new_date_iso(),
        "event_type": event_type,
        "source_app": source_app,
        "agent_id": agent_id,
        "agent_type": agent_type,
        "spec_id": spec_id,
        "plan_id": plan_id,
        "tool_name": tool_name,
        "path": path,
        "message": message,
        "data": json.dumps(data) if data else None,
        "blocked": blocked,
        "ask": ask,
        "pattern_name": pattern_name,
        "path_class": path_class
    }
    
    # Log locally for redundancy
    log_dir = os.path.join(os.environ.get("CLAUDE_PROJECT_DIR", "."), "logs")
    os.makedirs(log_dir, exist_ok=True)
    with open(os.path.join(log_dir, "telemetry.jsonl"), "a") as f:
        f.write(json.dumps(event) + "\n")
        
    # Send to live server
    try:
        requests.post(OBS_ENDPOINT, json=event, timeout=1)
    except Exception:
        pass

def new_date_iso():
    from datetime import datetime
    return datetime.utcnow().isoformat() + "Z"

if __name__ == "__main__":
    # Basic CLI for simple hook calls
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--event-type", required=True)
    parser.add_argument("--source-app", required=True)
    parser.add_argument("--agent-id")
    parser.add_argument("--agent-type")
    parser.add_argument("--spec-id")
    parser.add_argument("--message")
    parser.add_argument("--blocked", action="store_true")
    parser.add_argument("--ask", action="store_true")
    
    args = parser.parse_args()
    send_event(
        event_type=args.event_type,
        source_app=args.source_app,
        agent_id=args.agent_id,
        agent_type=args.agent_type,
        spec_id=args.spec_id,
        message=args.message,
        blocked=args.blocked,
        ask=args.ask
    )
