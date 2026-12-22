"""Run every lab's tests against its solution."""
import os
import pathlib
import subprocess
import sys

root = pathlib.Path(__file__).parent
env = dict(os.environ, LAB="solution")
failed = []
for test in sorted(root.glob("*/test_lab.py")):
    print(f"== {test.parent.name}", flush=True)
    if subprocess.run([sys.executable, test.name], cwd=test.parent, env=env).returncode:
        failed.append(test.parent.name)
print("FAILED: " + ", ".join(failed) if failed else "All labs pass")
sys.exit(bool(failed))
