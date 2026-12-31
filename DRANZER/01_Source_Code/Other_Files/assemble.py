"""Puts the source folders of this submission back into the layout in which the project runs: DRANZER/run/."""
from pathlib import Path
import shutil

source = Path(__file__).resolve().parents[1]
run = source.parent / "run"
shutil.copytree(source / "Other_Files", run, dirs_exist_ok=True)
shutil.copytree(source / "Backend", run / "backend", dirs_exist_ok=True)
shutil.copytree(source / "Frontend", run / "frontend", dirs_exist_ok=True)
shutil.copytree(source / "Database", run / "database", dirs_exist_ok=True, ignore=shutil.ignore_patterns("data"))
shutil.copytree(source / "Database" / "data", run / "data", dirs_exist_ok=True)
shutil.copy(run / "env.example.txt", run / ".env.example")
print(f"Ready: {run}")
