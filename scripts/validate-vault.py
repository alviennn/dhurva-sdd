"""Run the validator bundled with the lifecycle skill from a toolkit checkout."""
from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    skill = Path(__file__).resolve().parents[1] / "skills" / "sdd-lifecycle"
    run_path(str(skill / "scripts" / "validate-vault.py"), run_name="__main__")
