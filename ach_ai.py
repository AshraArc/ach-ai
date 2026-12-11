#!/usr/bin/env python3
"""Ach! AI Executable Shim."""

import sys
from ach_ai.cli import main_cli

if __name__ == "__main__":
    main_cli(sys.argv[1:])
