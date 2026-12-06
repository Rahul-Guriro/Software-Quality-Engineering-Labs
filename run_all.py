"""Runs every task script and saves its console output into Lab-XX/Output/results/.
Usage (from the repository root):   python run_all.py
Optional: python run_all.py Lab-03   (run only one lab)
"""
import subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent
only = sys.argv[1] if len(sys.argv) > 1 else None

for lab in sorted(root.glob("Lab-*")):
    if only and lab.name != only:
        continue
    for task in sorted((lab / "Tasks").glob("Task-*")):
        for script in sorted(task.glob("*.py")):
            print(f"Running {lab.name}/{task.name}/{script.name} ...")
            try:
                p = subprocess.run([sys.executable, str(script)], capture_output=True,
                                   text=True, timeout=240, cwd=task)
                out = p.stdout + ("\n--- stderr ---\n" + p.stderr if p.stderr else "")
            except subprocess.TimeoutExpired:
                out = "TIMEOUT: script took longer than 240 seconds"
            res = lab / "Output" / "results"
            res.mkdir(parents=True, exist_ok=True)
            (res / f"{task.name.lower()}-console-output.txt").write_text(out, encoding="utf-8")
            print(out)
