@
# Ach! AI (ach-ai)

**Universal AI Agent Orchestrator, Memory Bridge & Workspace Substrate**

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![MCP Protocol](https://img.shields.io/badge/protocol-MCP%202024--11--05-orange.svg)](#mcp-integration)

ach-ai connects autonomous AI agents (**Claude Code, Antigravity, Cursor, Aider, Codex, Gemini CLI**) to a shared, secret-scrubbed local memory bus.

---

## Capabilities

1. **Auto-Configuration (ach-ai setup)**:
   Scans the host machine for installed AI tools and auto-configures MCP servers, in-chat skills, and launchers.

2. **JSON-RPC 2.0 MCP Server (ach-ai mcp)**:
   Exposes sub-4ms FTS5 memory search, transcript recall, workspace transplanting, and tombstone purging to AI agents over stdio.

3. **Multi-Agent Orchestration (ach-ai run)**:
   Spawns sub-agents in isolated workspace directories while maintaining cross-agent memory.

---

## Quick Start

`bash
# 1. Auto-configure all AI agent environments
python ach_ai.py setup

# 2. Start MCP server for Cursor or Claude Code
python ach_ai.py mcp
`
---

## License

[MIT](LICENSE) © [AshraArc](https://github.com/AshraArc)
@
