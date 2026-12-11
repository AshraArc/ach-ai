"""Ach! AI CLI Parser & Subcommand Dispatcher."""

import sys
from .mcp_bridge import run_mcp_server
from .orchestrator import AgentOrchestrator
from .setup import setup_agent_environments

def main_cli(args=None):
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

    if args is None:
        args = sys.argv[1:]

    cmd = args[0].lower() if args else "help"

    if cmd in ("setup", "install", "init"):
        setup_agent_environments()
    elif cmd == "mcp":
        run_mcp_server()
    elif cmd in ("run", "spawn"):
        agent_name = args[1] if len(args) > 1 else "antigravity"
        task = args[2] if len(args) > 2 else None
        orch = AgentOrchestrator()
        orch.spawn_subagent(agent_name, task)
    elif cmd in ("version", "-v", "--version"):
        print("Ach! AI v1.0.0 — Universal AI Agent Orchestrator & Memory Substrate")
    else:
        print("""NAME
  ach-ai — Universal AI Agent Orchestrator and Memory Bridge

SYNOPSIS
  ach-ai setup               Auto-configure MCP and skills for installed AI agents
  ach-ai mcp                 Launch JSON-RPC 2.0 MCP Server for AI agents
  ach-ai run [agent] [task]  Spawn sub-agent process in isolated workspace
  ach-ai version             Show version information
""")
