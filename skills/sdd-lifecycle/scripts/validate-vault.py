"""Check INTENT acceptance IDs and their coverage in the UNITS Bolt table."""
import argparse
import re
import sys
from pathlib import Path


def meaningful_evidence(value):
    return bool(value and value.lower() not in {"-", "pending", "todo", "tbd"} and not value.startswith("<"))


def validate(project, close=False, unit=None):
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
    current_unit = None
    scoped_bolts = 0
    for line_no, line in enumerate(units.splitlines(), 1):
        line = line.strip()
        if not line.startswith("|"):
            columns = {}
            if re.match(r"^#{1,2}\s", line):
                heading = re.fullmatch(r"##\s+Unit\s+([\w.-]+)(?:\s*:.*)?", line)
                current_unit = heading.group(1) if heading else None
            continue
        cells = [v.strip().strip("`") for v in re.split(r"(?<!\\)\|", line[1:].removesuffix("|"))]
        if "Bolt" in cells:
            columns = {name: i for i, name in enumerate(cells)}
            required = {"Bolt", "Criteria", "Status", "Verification Evidence"}
            if not required.issubset(columns) or len(columns) != len(cells):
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
        if status == "done" and not meaningful_evidence(evidence):
            issues.append(f"{bolt}: done requires observed evidence")
        if close and (unit is None or unit == current_unit):
            scoped_bolts += 1
            if status != "done":
                issues.append(f"{bolt}: closure requires done status (found {status})")
            elif not evidence.startswith("PASS:") or not meaningful_evidence(evidence[5:].strip()):
                issues.append(f"{bolt}: closure requires PASS: followed by observed evidence")
    if close and unit is not None and not scoped_bolts:
        issues.append(f"Unit {unit}: no Bolts under a matching '## Unit {unit}: ...' heading")
    for ref in sorted(set(ids) - covered):
        issues.append(f"{ref}: no Bolt")
    return issues


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--close", action="store_true", help="require done status and recorded PASS evidence")
    parser.add_argument("--unit", help="limit closure checks to the Unit ID in a '## Unit ID: ...' heading")
    args = parser.parse_args()
    if args.unit is not None and not args.close:
        parser.error("--unit requires --close")
    try:
        errors = validate(args.project, args.close, args.unit)
    except (OSError, UnicodeError) as exc:
        errors = [str(exc)]
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print("Vault closure records OK" if args.close else "Vault structure OK")
    sys.exit(bool(errors))
