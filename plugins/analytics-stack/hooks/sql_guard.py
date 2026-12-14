"""
PreToolUse SQL guardrail for the analytics-stack plugin (adapted from nimrodfisher/data-analytics-skills, MIT; modified).

Finds SQL in the tool call about to run (a Bash call to a SQL client, or an
MCP tool input field such as `query`/`sql`), lints it with
skills/sql/scripts/sql_lint.py, and:

  - destructive statement (DROP, DELETE, TRUNCATE, UPDATE, ...) -> asks the
    user to confirm before it runs
  - "runs but wrong" risks (join fan-out, LEFT JOIN filters, BETWEEN dates,
    avg of ratios, integer division, ...) -> adds the warnings to Claude's
    context so it verifies the result; the query still runs
  - nothing found -> silent

Fail-open: any error exits 0 with no output, so the hook never breaks a session.
OFF by default. Enable with the environment variable ANALYTICS_STACK_SQL_GUARD=on.
"""

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PLUGIN_ROOT", Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(ROOT / "skills" / "sql" / "scripts"))

SQL_START = re.compile(r"^\s*(\(\s*)?(SELECT|WITH|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|TRUNCATE|MERGE|GRANT|REVOKE)\b", re.I)
SQL_CLIENTS = {
    "psql": "postgres", "snowsql": "snowflake", "bq": "bigquery", "duckdb": "duckdb",
    "sqlite3": "ansi", "mysql": "mysql", "clickhouse-client": "ansi", "clickhouse": "ansi",
    "trino": "ansi", "presto": "ansi", "spark-sql": "databricks", "databricks": "databricks",
    "sqlcmd": "sqlserver", "redshift": "redshift", "dbt": "ansi",
}
SQL_FIELDS = ("query", "sql", "statement", "sql_query", "query_text", "sqlQuery")
DIALECT_HINTS = ("bigquery", "snowflake", "postgres", "redshift", "databricks", "duckdb", "mysql")


def sql_from_bash(cmd: str) -> tuple[list[str], str]:
    words = re.findall(r"[\w.-]+", cmd)
    client = next((w for w in words if w in SQL_CLIENTS), None)
    if not client:
        return [], "ansi"
    chunks = re.findall(r"<<-?\s*['\"]?(\w+)['\"]?\n(.*?)\n\s*\1", cmd, re.S)
    found = [body for _, body in chunks]
    for q in re.findall(r"'((?:[^'\\]|\\.|'')*)'|\"((?:[^\"\\]|\\.)*)\"", cmd, re.S):
        s = q[0] or q[1]
        if SQL_START.search(s):
            found.append(s)
    return [s for s in found if SQL_START.search(s)], SQL_CLIENTS[client]


def sql_from_mcp(tool: str, tool_input: dict) -> tuple[list[str], str]:
    found = [v for k, v in tool_input.items() if k in SQL_FIELDS and isinstance(v, str) and SQL_START.search(v)]
    dialect = next((d for d in DIALECT_HINTS if d in tool.lower()), "ansi")
    return found, dialect


def main() -> None:
    if os.environ.get("ANALYTICS_STACK_SQL_GUARD", "").lower() != "on":
        return
    event = json.load(sys.stdin)
    tool = event.get("tool_name", "")
    tool_input = event.get("tool_input") or {}
    if tool == "Bash":
        sqls, dialect = sql_from_bash(tool_input.get("command", ""))
    elif tool.startswith("mcp__"):
        sqls, dialect = sql_from_mcp(tool, tool_input)
    else:
        return
    if not sqls:
        return

    from sql_lint import lint_sql  # noqa: E402  (path set above)

    issues = [i for s in sqls for i in lint_sql(s, dialect)]
    destructive = [i for i in issues if i["category"] == "safety"]
    risks = [i for i in issues if i["severity"] in ("ERROR", "WARN") and i["category"] != "safety"]
    if not destructive and not risks:
        return

    out = {"hookEventName": "PreToolUse"}
    if destructive:
        out["permissionDecision"] = "ask"
        out["permissionDecisionReason"] = "SQL guardrail: " + "; ".join(sorted({i["message"] for i in destructive}))
    if risks:
        lines = "\n".join(f"- [{i['severity']}] {i['rule']}: {i['message']}" for i in risks)
        out["additionalContext"] = (
            "analytics-stack SQL guardrail flagged risks in this query. Before reporting its result, "
            "verify each one (see the sql skill and its SQL-traps reference) and tell the user what you checked:\n"
            + lines
        )
    print(json.dumps({"hookSpecificOutput": out}))


if __name__ == "__main__":
    try:
        main()
    except Exception:  # fail open
        pass
    sys.exit(0)
