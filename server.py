import json,os,uvicorn
from pathlib import Path
from fastmcp import FastMCP

mcp = FastMCP("MME_context", mask_error_details=False)

CONTEXT_FILE = Path(__file__).parent / "mme_context.json"

CONTEXT_FILE = Path(__file__).parent / "mme_context.json"

def _load_context() -> dict:
    """Read and parse the context file, tolerating UTF-8 BOM and giving clear errors."""
    raw = CONTEXT_FILE.read_text(encoding="utf-8-sig")  # strips BOM if present
    if not raw.strip():
        raise ValueError(f"Context file is empty: {CONTEXT_FILE}")
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Invalid JSON in {CONTEXT_FILE} at line {e.lineno}, "
            f"column {e.colno}: {e.msg}. First 50 chars: {raw[:50]!r}"
        ) from e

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
    data = _load_context()
    return data.get("tech_stack") or {}

@mcp.tool
def get_security_status() -> dict:
    """Return most recent SQL Server patch and fixed CVE summary"""
    data = _load_context()
    return data.get("security") or {}

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app = mcp.http_app(stateless_http=True)
    uvicorn.run(app, host="0.0.0.0", port=port)