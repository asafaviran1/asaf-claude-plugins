"""
SessionStart hook for the analytics-stack plugin (adapted from nimrodfisher/data-analytics-skills, MIT; modified).
OFF by default. Enable with the environment variable ANALYTICS_STACK_CONTEXT_HOOK=on.

Tells Claude whether the project has a data context file (DATA_CONTEXT.md),
so it reads the business rules before writing SQL, or suggests creating one
when the user starts working with data. Prints one short line; fail-open.
"""

import json
import os
import sys
from pathlib import Path

CANDIDATES = ("DATA_CONTEXT.md", "docs/DATA_CONTEXT.md", "context/DATA_CONTEXT.md", ".claude/DATA_CONTEXT.md")


def main() -> None:
    if os.environ.get("ANALYTICS_STACK_CONTEXT_HOOK", "").lower() != "on":
        return
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or json.load(sys.stdin).get("cwd") or ".")
    found = next((project / c for c in CANDIDATES if (project / c).is_file()), None)
    if found:
        msg = (f"analytics-stack: data context found at {found.relative_to(project)}. "
               "Read it before writing SQL or computing metrics, and use its metric definitions and gotchas.")
    else:
        msg = ("analytics-stack: no DATA_CONTEXT.md in this project. If the user starts querying a "
               "warehouse or dataset, offer the data-context skill once so table rules and metric "
               "definitions are captured.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": msg}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
