"""Run the deterministic zero-token lane router bundled with the lifecycle skill."""
from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    skill = Path(__file__).resolve().parents[1] / "skills" / "sdd-lifecycle"
    run_path(str(skill / "scripts" / "route_lane.py"), run_name="__main__")
