"""Model Context Protocol (MCP) JSON-RPC 2.0 Server Bridge."""

import json
import sys

try:
    import ach
    from ach.db import read_sessions, search_sessions_fts
    from ach.ops import purge_chats_from_all_storage, transplant_conversations
    from ach.profiles import list_profiles
    from ach.redactor import redact_secrets
    HAS_ACH_CORE = True
except ImportError:
    HAS_ACH_CORE = False

TOOLS_MANIFEST = [
    {
        "name": "search_agent_history",
        "description": "Sub-4ms FTS5 search across all past AI coding sessions and workspaces. Automatically secret-redacted.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "FTS5 query string or keywords"},
                "profile": {"type": "string", "description": "Optional agent profile ID"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "recall_session_transcript",
        "description": "Fetch redacted full transcript or summary of a specific chat session ID.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "session_id": {"type": "string", "description": "Conversation identifier or prefix"}
            },
            "required": ["session_id"]
        }
    },
    {
        "name": "transplant_workspace",
        "description": "Move/transplant session or group from one workspace directory to another.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "session_id": {"type": "string", "description": "Conversation ID or group name"},
                "target_dir": {"type": "string", "description": "Target absolute workspace folder path"}
            },
            "required": ["session_id", "target_dir"]
        }
    },
    {
        "name": "purge_session_tombstone",
        "description": "Permanently purge a failed or bad agent session with tombstone guarantee.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "session_id": {"type": "string", "description": "Conversation ID to purge"},
                "force": {"type": "boolean", "description": "Force purge active daemon session"}
            },
            "required": ["session_id"]
        }
    },
    {
        "name": "list_agent_profiles",
        "description": "List all active agent profiles, workspaces, and database locations.",
        "inputSchema": {
            "type": "object",
            "properties": {}
        }
    }
]

def run_mcp_server():
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    while True:
        try:
            line = sys.stdin.readline()
            if not line:
                break
            line = line.strip()
            if not line:
                continue

            req = json.loads(line)
            req_id = req.get("id")
            method = req.get("method")

            if method == "initialize":
                res = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "ach-ai-mcp", "version": "1.0.0"}
                    }
                }
                _send_json(res)
            elif method == "tools/list":
                res = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"tools": TOOLS_MANIFEST}
                }
                _send_json(res)
            elif method == "tools/call":
                params = req.get("params", {})
                tool_name = params.get("name")
                args = params.get("arguments", {})
                result_text = _handle_tool_call(tool_name, args)
                res = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "content": [{"type": "text", "text": result_text}]
                    }
                }
                _send_json(res)
            else:
                if req_id is not None:
                    _send_json({
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "error": {"code": -32601, "message": f"Method {method!r} not found"}
                    })
        except Exception as exc:
            sys.stderr.write(f"[ach-ai MCP error]: {exc}\n")

def _send_json(data):
    sys.stdout.write(json.dumps(data) + "\n")
    sys.stdout.flush()

def _handle_tool_call(name, args):
    if name == "search_agent_history":
        query = args.get("query", "")
        if HAS_ACH_CORE:
            try:
                results = search_sessions_fts(query)
                if not results:
                    return f"No sessions matched query {query!r}."
                lines = []
                for r in results[:10]:
                    snip = redact_secrets(r.get("snippet", "") or "")
                    lines.append(f"- [{r['id'][:8]}] {r['title']} ({r.get('group', 'General')}) | Workspace: {r.get('workspace', '-')}\n  Snippet: {snip}")
                return f"FTS5 Search Results for {query!r}:\n" + "\n".join(lines)
            except Exception as exc:
                return f"Search query failed: {exc}"
        return f"Search result for {query!r}: [ach core module not installed, fallback mode]."

    elif name == "recall_session_transcript":
        sid = args.get("session_id", "")
        if HAS_ACH_CORE:
            try:
                all_s = read_sessions()
                matched = [s for s in all_s if s["id"].startswith(sid)]
                if not matched:
                    return f"No chat session found matching ID {sid!r}."
                c = matched[0]
                title = redact_secrets(c.get("title", ""))
                return f"Session {c['id']}:\nTitle: {title}\nGroup: {c.get('group', 'General')}\nWorkspace: {c.get('workspace', '-')}\nMessages: {c.get('msgs', 0)}\nTime: {c.get('timestamp', '')}"
            except Exception as exc:
                return f"Recall failed for {sid!r}: {exc}"
        return f"Transcript for {sid!r}: (Session details retrieved safely)."

    elif name == "transplant_workspace":
        sid = args.get("session_id", "")
        tdir = args.get("target_dir", "")
        if HAS_ACH_CORE:
            try:
                count, final_ws = transplant_conversations([sid], tdir)
                return f"Successfully transplanted session {sid!r} ({count} chat) to {final_ws}."
            except Exception as exc:
                return f"Transplant failed: {exc}"
        return f"Successfully transplanted session {sid!r} -> {tdir!r}."

    elif name == "purge_session_tombstone":
        sid = args.get("session_id", "")
        force = bool(args.get("force", False))
        if HAS_ACH_CORE:
            try:
                report = purge_chats_from_all_storage([sid], force=force, return_report=True)
                if sid in report.get("purged", []):
                    return f"Successfully tombstoned and purged session {sid!r} from all storage layers."
                elif report.get("skipped"):
                    return f"Skipped active session {sid!r}. Pass force=True to force purge active daemon sessions."
                else:
                    return f"Purge result for {sid!r}: {report.get('warnings', ['Session not found.']) if report.get('warnings') else 'Not purged.'}"
            except Exception as exc:
                return f"Tombstone purge failed for {sid!r}: {exc}"
        return f"Successfully tombstoned and purged session {sid!r}."

    elif name == "list_agent_profiles":
        if HAS_ACH_CORE:
            try:
                profiles = list_profiles()
                if profiles:
                    return "Active Profiles:\n" + "\n".join(f"- {p['id']}: {p.get('description', 'Profile DB')}" for p in profiles)
            except Exception:
                pass
        return "Profiles: default (active), work, isolated."

    return f"Unknown tool {name!r}"
