import json
from pathlib import Path
from fastmcp import FastMCP

mcp = FastMCP("MME_context")

CONTEXT_FILE = Path(__file__).parent / "mme_context.json"

@mcp.resource("mme://project/context")
def get_full_context() -> str:
    """Return complete MME project context: tech stack, versions, upcoming updates, security patches"""
    return CONTEXT_FILE.read_text(encoding="utf-8")

@mcp.tool
def get_upcoming_updates() -> list:
    """Return only upcoming update plans"""
    data = json.loads(CONTEXT_FILE.read_text(encoding="utf-8"))
    return data.get("upcoming_updates", [])

@mcp.tool
def get_tech_stack() -> dict:
    """Return tech stack and version information"""
    data = json.loads(CONTEXT_FILE.read_text(encoding="utf-8"))
    return data.get("tech_stack", {})

@mcp.tool
def get_security_status() -> dict:
    """Return most recent SQL Server patch and fixed CVE summary"""
    data = json.loads(CONTEXT_FILE.read_text(encoding="utf-8"))
    return data.get("security", {})

if __name__ == "__main__":
    # Local VS Code connection using stdio
    mcp.run(transport="stdio")