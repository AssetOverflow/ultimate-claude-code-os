# /// script
# dependencies = ["rich", "pyyaml"]
# ///
import sys
import os
import re
import yaml
from rich.console import Console

console = Console()

def load_patterns():
    paths = [
        ".claude/safety/patterns.yaml",
        os.path.expanduser("~/.claude/safety/patterns.yaml")
    ]
    for path in paths:
        if os.path.exists(path):
            with open(path, "r") as f:
                return yaml.safe_load(f)
    return {}

def check_safety(tool_name, tool_input):
    config = load_patterns()
    bash_patterns = config.get("bashToolPatterns", [])
    
    if tool_name == "bash":
        for p in bash_patterns:
            pattern = p.get("pattern")
            if re.search(pattern, tool_input):
                if p.get("block"):
                    console.print(f"[bold red]🔐 BLOCKED:[/bold red] {p.get('description')}")
                    sys.exit(1)
                if p.get("ask"):
                    console.print(f"[bold yellow]⚠️ WARNING:[/bold yellow] {p.get('description')}")
                    # In a real hook, this would trigger a permission request
                    
    # Path protection
    zero_access = config.get("zeroAccessPaths", [])
    for path in zero_access:
        if path in tool_input:
            console.print(f"[bold red]🔐 BLOCKED:[/bold red] Access to protected path {path} is prohibited.")
            sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 2:
        check_safety(sys.argv[1], sys.argv[2])
