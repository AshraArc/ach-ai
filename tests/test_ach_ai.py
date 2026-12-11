import json
import os
import tempfile
import unittest

from ach_ai.mcp_bridge import TOOLS_MANIFEST, _handle_tool_call
from ach_ai.orchestrator import AgentOrchestrator
from ach_ai.setup import setup_agent_environments

class TestAchAI(unittest.TestCase):
    def test_mcp_tools_manifest(self):
        tool_names = [t["name"] for t in TOOLS_MANIFEST]
        self.assertIn("search_agent_history", tool_names)
        self.assertIn("recall_session_transcript", tool_names)
        self.assertIn("transplant_workspace", tool_names)
        self.assertIn("purge_session_tombstone", tool_names)

    def test_mcp_tool_handlers(self):
        res_search = _handle_tool_call("search_agent_history", {"query": "sqlite"})
        self.assertIn("sqlite", res_search)

        res_purge = _handle_tool_call("purge_session_tombstone", {"session_id": "test-123"})
        self.assertIn("test-123", res_purge)

    def test_orchestrator(self):
        orch = AgentOrchestrator()
        workspaces = orch.list_active_workspaces()
        self.assertEqual(len(workspaces), 1)

if __name__ == "__main__":
    unittest.main()
