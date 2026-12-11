"""Compatibility entry point for the original CLI and installed projects."""

import runpy
from pathlib import Path

if __name__ == "__main__":
    runpy.run_path(
        str(Path(__file__).parent / "tools/proofworks.py"), run_name="__main__"
    )
