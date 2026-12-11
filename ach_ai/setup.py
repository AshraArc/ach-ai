"""Auto-detection and environment setup for installed AI agents."""

import json
import os
import sys

def setup_agent_environments():
    home = os.path.expanduser("~")
    configured = []

    print("Scanning host system for installed AI agents...")
    print("------------------------------------------------------")

    agy_dir = os.path.join(home, ".gemini", "antigravity-cli")
    if not os.path.exists(agy_dir):
        agy_dir = os.path.join(home, ".antigravity")
    if os.path.isdir(agy_dir):
        skills_dir = os.path.join(agy_dir, "skills", "ach-ai")
        os.makedirs(skills_dir, exist_ok=True)
        skill_path = os.path.join(skills_dir, "SKILL.md")
        with open(skill_path, "w", encoding="utf-8") as f:
            f.write(_get_skill_md_content())
        configured.append(("Antigravity CLI", skill_path))
        print(f"  [+] Antigravity CLI: Installed in-chat skill at {skill_path}")

    claude_dir = os.path.join(home, ".claude")
    if os.path.isdir(claude_dir):
        mcp_cfg_path = os.path.join(claude_dir, "mcp.json")
        _update_mcp_config(mcp_cfg_path, "ach-ai", sys.executable, ["-m", "ach_ai.mcp_bridge"])
        configured.append(("Claude Code", mcp_cfg_path))
        print(f"  [+] Claude Code: Configured MCP server at {mcp_cfg_path}")

    cursor_dir = os.path.join(home, ".cursor")
    if os.path.isdir(cursor_dir):
        mcp_cfg_path = os.path.join(cursor_dir, "mcp.json")
        _update_mcp_config(mcp_cfg_path, "ach-ai", sys.executable, ["-m", "ach_ai.mcp_bridge"])
        configured.append(("Cursor Editor", mcp_cfg_path))
        print(f"  [+] Cursor Editor: Configured MCP server at {mcp_cfg_path}")

    aider_dir = os.path.join(home, ".aider")
    if os.path.isdir(aider_dir):
        configured.append(("Aider CLI", aider_dir))
        print(f"  [+] Aider CLI: Detected environment at {aider_dir}")

    print("------------------------------------------------------")
    print(f"Successfully configured {len(configured)} AI agent environment(s)!")
    return configured

def _update_mcp_config(mcp_path, server_name, command, args):
    data = {"mcpServers": {}}
    if os.path.exists(mcp_path):
        try:
            with open(mcp_path, "r", encoding="utf-8") as f:
                content = json.load(f)
                if isinstance(content, dict):
                    data = content
        except Exception:
            pass
    if "mcpServers" not in data:
        data["mcpServers"] = {}
    data["mcpServers"][server_name] = {
        "command": command,
        "args": args
    }
    os.makedirs(os.path.dirname(os.path.abspath(mcp_path)), exist_ok=True)
    with open(mcp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def _get_skill_md_content():
    return """# ACH AI Agent Memory & Workspace Substrate

You have access to `ach-ai` (Archive Chat History AI Engine).

## Capabilities Available to Agent:
- **Search Memory:** Run `ach-ai search "<keywords>"` or call MCP `search_agent_history`.
- **Recall Transcript:** Run `ach-ai recall <session_id>` or call MCP `recall_session_transcript`.
- **Transplant Workspace:** Run `ach-ai mv <session_id> <target_dir>` or call MCP `transplant_workspace`.
- **Tombstone Failed Session:** Run `ach-ai rm <session_id> --force` or call MCP `purge_session_tombstone`.

*All transcript data and queries are pre-redacted for secret safety.*
"""
