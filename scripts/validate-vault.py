"""Check INTENT acceptance IDs and their coverage in the UNITS Bolt table."""
import argparse
import re
import sys
from pathlib import Path


def validate(project):
    vault = project / "docs" / "vault"
    intent = (vault / "INTENT.md").read_text(encoding="utf-8-sig")
    units = (vault / "UNITS.md").read_text(encoding="utf-8-sig")
    ids = re.findall(r"^\s*[-*]\s+(?:\[[ xX]\]\s+)?(AC-\d+)\b", intent, re.M)
    issues = []
    if not ids or len(ids) != len(set(ids)):
        issues.append("INTENT: missing or duplicate AC definitions")
    covered = set()
    bolts = set()
    columns = {}
    for line_no, line in enumerate(units.splitlines(), 1):
        if not line.strip().startswith("|"):
            columns = {}
            continue
        cells = [v.strip().strip("`") for v in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if "Bolt" in cells:
            columns = {name: i for i, name in enumerate(cells)}
            required = {"Bolt", "Criteria", "Status", "Verification Evidence"}
            if not required.issubset(columns):
                issues.append(f"UNITS:{line_no}: update Bolt table with Criteria, Status and Verification Evidence")
                columns = {}
            continue
        if not columns or all(re.fullmatch(r":?-+:?", v) for v in cells):
            continue
        if len(cells) != len(columns):
            issues.append(f"UNITS:{line_no}: invalid column count")
            continue
        bolt = cells[columns["Bolt"]]
        if not bolt or bolt in bolts:
            issues.append(f"UNITS:{line_no}: missing or duplicate Bolt ID")
        bolts.add(bolt)
        refs = [v for v in re.split(r"[,\s]+", cells[columns["Criteria"]]) if v]
        if not refs or set(refs) - set(ids):
            issues.append(f"{bolt}: missing or unknown AC reference")
        covered.update(refs)
        status = cells[columns["Status"]]
        evidence = cells[columns["Verification Evidence"]]
        if status not in {"todo", "in-progress", "done"}:
            issues.append(f"{bolt}: invalid status")
        if status == "done" and (not evidence or evidence.lower() in {"-", "pending", "todo", "tbd"} or evidence.startswith("<")):
            issues.append(f"{bolt}: done requires observed evidence")
    for ref in sorted(set(ids) - covered):
        issues.append(f"{ref}: no Bolt")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    try:
        errors = validate(parser.parse_args().project)
    except (OSError, UnicodeError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Vault structure OK")
    sys.exit(bool(errors))
