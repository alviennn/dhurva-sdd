"""Offline SDD workflow. Never import code from the inspected project."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
from runpy import run_path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROUTE = run_path(str(HERE / "route_lane.py"))["route_task"]
VAULT = run_path(str(HERE / "validate-vault.py"))
SKIP = {".git", ".sdd", ".venv", "venv", "node_modules", "__pycache__", ".next",
        "dist", "build", "vendor", "coverage", "target", ".gradle", ".idea", ".agents"}
MANIFEST = {"package.json", "composer.json", "pyproject.toml", "go.mod", "Cargo.toml",
            "pubspec.yaml", "requirements.txt", "pom.xml", "build.gradle", "build.gradle.kts"}
SOURCE = {".py", ".ts", ".tsx", ".js", ".jsx", ".vue", ".svelte", ".php", ".java", ".rs",
          ".go", ".cs", ".swift", ".kt", ".dart", ".html", ".rb", ".cpp", ".c", ".ipynb"}


def local(root, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute() or Path(name).drive:
        raise ValueError("expected project-relative path")
    path = root / name
    if ".." in Path(name).parts or not path.resolve().is_relative_to(root):
        raise ValueError("path escapes project")
    return path


def digest(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(65536), b""):
            h.update(chunk)
        return h.hexdigest()


def inventory(root):
    def fail(error):
        raise error

    for base, dirs, names in os.walk(root, onerror=fail):
        folder = Path(base)
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".")
                         and not (folder / d).is_symlink() and (folder / d).resolve().is_relative_to(root))
        for name in sorted(names):
            path = folder / name
            if not name.startswith(".") and not path.is_symlink() and path.is_file():
                yield path.relative_to(root).as_posix()


def result(evidence, next_step, issues=None, warnings=None):
    return dict(status="BLOCKED" if issues else "WARNING" if warnings else "READY",
                evidence=evidence, issues=(issues or []) + (warnings or []), next_step=next_step)


def inspect(root, a):
    files = [p for p in inventory(root) if not p.startswith(("docs/vault/", "skills/sdd-lifecycle/"))]
    manifests = [p for p in files if Path(p).name in MANIFEST]
    sources = [p for p in files if Path(p).suffix in SOURCE]
    issues, warnings = [], []
    if re.search(r"\b(legacy rebuild|rewrite|bangun ulang|migrasi platform)\b", a.task, re.I):
        kind = "migration"
        if not sources:
            issues.append("Identify legacy source and contracts")
    elif any(p.startswith(("apps/", "packages/")) for p in manifests) or "pnpm-workspace.yaml" in files:
        kind = "hybrid"
    elif sources:
        kind = "existing"
    elif manifests:
        kind = "starterkit"
    elif all(Path(p).suffix.lower() in {".md", ".txt", ".mdc"} for p in files):
        kind = "greenfield"
    else:
        kind = "unknown"
        issues.append("Clarify workspace type")
    decision = ROUTE(task=a.task, files=a.file, risk=a.risk)
    lane = decision["lane"]
    if kind in {"migration", "greenfield"} or a.risk == "high" or any(
            "high-risk" in reason for reason in decision["reasons"]):
        lane = "guarded"
    patterns = [p for p in sources if set(Path(p).parts) & {
        "components", "routes", "api", "models", "services", "layouts", "tests", "auth"}]
    checks = {}
    for labels, required in ((a.require, True), (a.optional, False)):
        for label in labels:
            checks[label] = bool(shutil.which(label))
            if not checks[label]:
                (issues if required else warnings).append("Missing tool: " + label)
    for key in a.env:
        if not re.fullmatch("[A-Za-z_][A-Za-z0-9_]*", key):
            raise ValueError("provide environment names only")
        if not os.environ.get(key):
            issues.append("Missing environment name: " + key)
    for name in a.skill:
        if not re.fullmatch(r"[\w-]+", name):
            raise ValueError("invalid skill directory name")
        if not (HERE.parents[1] / name / "SKILL.md").is_file():
            issues.append("Missing sibling skill: " + name)
    stage = "Intent" if kind == "greenfield" else "Ground"
    ev = dict(kind=kind, stage=stage, lane=lane, reasons=decision["reasons"], manifests=manifests,
              sources=sources[:10], patterns=patterns[:15], tools=checks,
              reuse="Review local candidates and callers before extending" if patterns else "UNVERIFIED")
    return result(ev, "Resolve issues and repeat inspect" if issues else
                  stage + ": verify scope, contracts and prerequisites for " + lane, issues, warnings)


def definitions(path):
    import ast
    if path.suffix != ".py":
        return None
    try:
        tree = ast.parse(path.read_bytes())
    except (SyntaxError, ValueError, RecursionError):
        return None
    return {node.name: node.lineno for node in tree.body
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))}


def bind(root, a):
    hashes, issues, symbols = {}, [], {}
    for name in a.new:
        if os.path.lexists(local(root, name)):
            issues.append("Already exists: " + name)
    for name in a.file:
        path = local(root, name)
        if not path.is_file():
            issues.append("Missing: " + name)
        else:
            hashes[name] = digest(path)
    for item in a.expect + a.symbol:
        name, claim = item.rsplit(":", 1)
        path = local(root, name)
        if not path.is_file():
            issues.append("Missing: " + name)
            continue
        hashes[name] = digest(path)
        if item in a.expect and hashes[name] != claim:
            issues.append("Contract changed: " + name)
        if item in a.symbol:
            index = definitions(path)
            if index is None or claim not in index:
                issues.append("UNVERIFIED symbol: " + item)
            else:
                symbols[item] = index[claim]
    if not (hashes or a.new or issues):
        raise ValueError("empty claims")
    return result(dict(files=hashes, symbols=symbols, planned=a.new),
                  "Reconcile claims and rebind" if issues else "Run the scoped Bolt", issues)


def preview(root, a):
    if a.surface in {"cli", "tweak"}:
        return result({}, "Check affected area and action" if a.surface == "tweak" else "Test CLI output")
    if a.surface not in {"web", "native"}:
        raise ValueError("choose a surface")
    targets = {"direction": a.file[0] if a.file else None, "mobile": a.mobile, "recovery": a.recovery}
    if a.surface == "web":
        targets["desktop"] = a.desktop
    missing = []
    for role, name in targets.items():
        if not name or not local(root, name).is_file() or not local(root, name).stat().st_size:
            missing.append("UNVERIFIED: " + role)
    return result(targets, "Supply missing previews" if missing else
                  "Inspect artifacts manually and request Gate 2 approval", missing)


ACTIONS = {"inspect": inspect, "bind": bind, "preview": preview}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=ACTIONS)
    parser.add_argument("project", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--task", default="")
    parser.add_argument("--risk", choices=["low", "medium", "high"])
    for flag in ("file", "require", "optional", "env", "skill"):
        parser.add_argument("--" + flag, action="append", default=[])
    for key in ("new", "expect", "symbol"):
        parser.add_argument("--" + key, action="append", default=[])
    for key in ("surface", "desktop", "mobile", "recovery"):
        parser.add_argument("--" + key)
    a = parser.parse_args()
    try:
        root = a.project.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("invalid project")
        data = ACTIONS[a.action](root, a)
        code = int(data["status"] == "BLOCKED")
    except (ValueError, KeyError, TypeError, OSError, RuntimeError) as exc:
        data = result({}, "Correct input and retry", ["Invalid or inaccessible input: " + type(exc).__name__])
        code = 2
    print(json.dumps(dict(version=1, action=a.action, **data), indent=None if a.json else 2))
    return code


if __name__ == "__main__":
    sys.exit(main())
