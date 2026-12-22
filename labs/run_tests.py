"""Run every lab's tests against its solution."""
import os
import pathlib
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

root = pathlib.Path(__file__).parent


def run(test):
    result = subprocess.run([sys.executable, test.name], cwd=test.parent, capture_output=True, text=True,
                            env=dict(os.environ, LAB="solution"))
    return test.parent.name, result.returncode, result.stderr


total, failed = 0, []
with ThreadPoolExecutor(4) as pool:
    for name, code, output in pool.map(run, sorted(root.glob("*/test_lab.py"))):
        count = re.search(r"Ran (\d+) test", output)
        total += int(count[1]) if count else 0
        print(f"{'FAILED' if code else 'ok':7}{name}")
        if code:
            failed.append(name)
            print(output)
print("FAILED: " + ", ".join(failed) if failed else f"All labs pass, {total} tests")
sys.exit(bool(failed))
