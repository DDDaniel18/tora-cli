#!/usr/bin/env python3
"""Run tora straight from a clone, without installing it."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tora_cli import main  # noqa: E402

main()
