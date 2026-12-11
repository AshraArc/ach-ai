"""Multi-agent orchestrator & workspace execution coordinator."""

import os
import subprocess
import sys

class AgentOrchestrator:
    def __init__(self, workspace_dir=None):
        self.workspace_dir = os.path.abspath(workspace_dir) if workspace_dir else os.getcwd()

    def spawn_subagent(self, agent_cmd, task_prompt=None, env_vars=None):
        env = os.environ.copy()
        if env_vars:
            env.update(env_vars)

        print(f"Spawning sub-agent in workspace: {self.workspace_dir}")
        cmd = [agent_cmd]
        if task_prompt:
            cmd.append(task_prompt)

        try:
            proc = subprocess.Popen(
                cmd,
                cwd=self.workspace_dir,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            return proc
        except Exception as exc:
            print(f"Failed to spawn sub-agent {agent_cmd!r}: {exc}", file=sys.stderr)
            return None

    def list_active_workspaces(self):
        return [self.workspace_dir]
