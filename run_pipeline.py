"""
Master execution script for Mutual Fund Analytics.
Runs the project's data ingestion and analytics modules.
"""

import subprocess
import sys

def run_script(script):
    """Execute a Python script and stop if it fails."""
    print(f"\nRunning {script}...")
    subprocess.run(
        [sys.executable, script],
        check=True
    )
    print(f"Completed: {script}")


if __name__ == "__main__":
    print("Mutual Fund Analytics Pipeline")
    print("Review execution order before adding more scripts.")