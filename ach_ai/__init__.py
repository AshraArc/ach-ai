"""Ach! AI Package — Universal AI Agent Orchestrator & Memory Bridge."""

__version__ = "3.0.0"
__author__ = "AshraArc"

from .mcp_bridge import run_mcp_server
from .orchestrator import AgentOrchestrator
from .setup import setup_agent_environments

def main():
    import sys
    from .cli import main_cli
    main_cli(sys.argv[1:])
