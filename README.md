# Ach! AI (`ach-ai`)

**Universal AI Agent Orchestrator, Memory Bridge & Multi-Workspace Substrate**

[![Release](https://img.shields.io/badge/release-v1.0.0-blue.svg)](https://github.com/AshraArc/ach-ai/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![MCP Protocol](https://img.shields.io/badge/protocol-MCP%202024--11--05-orange.svg)](#mcp-protocol-tools-reference)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)](#quick-start)

`ach-ai` is a zero-dependency, local-first **orchestrator and shared memory bus** designed specifically for autonomous AI coding agents (**Claude Code, Antigravity CLI, Cursor, Aider, Codex, and Gemini CLI**).

It bridges the gap between disparate AI tools by providing sub-4ms FTS5 memory recall, pre-index secret redaction, cross-workspace session transplanting, and permanent tombstone deletion—accessible via CLI, Python API, or Model Context Protocol (MCP).

---

## Key Highlights

- **Universal MCP Server Bridge (`ach-ai mcp`)**: Exposes JSON-RPC 2.0 tools over `stdio` so Claude, Cursor, or custom agent swarms can search, recall, and manage workspaces without token waste.
- **Auto-Environment Detection (`ach-ai setup`)**: Scans the host machine for installed AI agents and configures MCP settings (`mcp.json`) and in-chat skills (`SKILL.md`) in one command.
- **Pre-Index Secret Redaction**: 3-stage pipeline (PEM keys, token prefixes, gated Shannon entropy) strips API keys and credentials before storing or serving memory to agents.
- **Guaranteed Tombstone Purge**: Permanent `deleted_sessions` registry ensures failed or hallucinated agent sessions stay deleted—even if background watchers or running AI daemons write to transcript logs.
- **Multi-Workspace Substrate**: Transplant (`mv`) and isolate agent sessions across microservices and monorepos while preserving task context.
- **Zero Required Dependencies**: Runs on standard Python 3.8+ using `stdlib` and SQLite FTS5 across **Windows, Linux, and macOS**.

---

## Why `ach-ai`? The Problem It Solves

Modern AI coding agents store their session logs, transcripts, and context in isolated, proprietary walled gardens (`~/.claude/`, `~/.gemini/antigravity-cli/`, `.cursor/`).

When running a fleet of agents across frontend, backend, and infrastructure code:
1. **Agent B cannot see what Agent A solved** 2 hours ago.
2. **Passing full transcripts between agents burns thousands of tokens** and risks context overflow.
3. **Pasting secrets or API keys into agent chats permanently pollutes** search indexes and shared logs.
4. **Deleting a failed session often leaves orphan transcript files** that get re-indexed when the agent daemon restarts.

`ach-ai` fixes all four problems by acting as a **fast, secret-safe local context bus**.

---

## Quick Start

### 1. Auto-Configure AI Agent Environments
```bash
python ach_ai.py setup
```
*Output:*
```text
Scanning host system for installed AI agents...
------------------------------------------------------
  [+] Claude Code: Configured MCP server at ~/.claude/mcp.json
  [+] Cursor Editor: Configured MCP server at ~/.cursor/mcp.json
------------------------------------------------------
Successfully configured AI agent environment(s)!
```

### 2. Launch Universal MCP Server
```bash
python ach_ai.py mcp
```

### 3. Spawn Sub-Agent in Isolated Workspace
```bash
python ach_ai.py run antigravity "Fix memory leak in auth service"
```

---

## MCP Protocol Tools Reference

When running `ach-ai mcp`, the following tools are exposed over JSON-RPC 2.0 to connected AI agents:

| Tool Name | Description | Parameters |
| :--- | :--- | :--- |
| `search_agent_history` | Sub-4ms FTS5 search across all past AI coding sessions | `query` (string), `profile` (optional string) |
| `recall_session_transcript` | Retrieve full redacted transcript or summary of a session | `session_id` (string) |
| `transplant_workspace` | Move/transplant session or notebook group to another workspace | `session_id` (string), `target_dir` (string) |
| `purge_session_tombstone` | Permanently purge a failed agent session with tombstone guarantee | `session_id` (string), `force` (boolean) |
| `list_agent_profiles` | List all active agent profiles, workspaces, and database locations | None |

---

## Directory Structure

```text
ach-ai/
├── ach_ai/
│   ├── __init__.py         # Package entry & metadata (v1.0.0)
│   ├── cli.py              # Subcommand parser & dispatcher
│   ├── mcp_bridge.py       # Universal Model Context Protocol (MCP) Server
│   ├── orchestrator.py     # Sub-agent spawner & multi-workspace coordinator
│   └── setup.py            # Auto-installer for Claude, Cursor, Antigravity, Aider
├── docs/
│   ├── index.html          # Web page landing page (GitHub Pages)
│   ├── robots.txt          # Search engine indexing rules
│   └── sitemap.xml         # Site map XML
├── tests/
│   └── test_ach_ai.py      # Unit & integration test suite
├── ach_ai.py               # Main CLI executable shim
├── pyproject.toml          # Zero-dependency package configuration
├── README.md               # Documentation & Agent API reference
└── .gitignore              # Git ignore rules
```

---

## License

[MIT](LICENSE) © [AshraArc](https://github.com/AshraArc)
