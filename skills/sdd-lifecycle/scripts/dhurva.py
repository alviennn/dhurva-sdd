"""Manage Dhurva SDD in the current user's home. Python 3.10+, standard library."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.request import urlopen

REPO = "alviennn/dhurva-sdd"
TREE = f"https://api.github.com/repos/{REPO}/git/trees/main?recursive=1"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
CLI = "skills/sdd-lifecycle/scripts/dhurva.py"
RULE = "rules/GLOBAL_SDD.md"
SKILLS = ("sdd-lifecycle", "sdd-teach", "ponytail", "playwright-cli")
AGENTS = {"codex": ".codex/AGENTS.md", "claude": ".claude/CLAUDE.md",
          "antigravity": ".gemini/config/GEMINI.md"}
STATE = ".dhurva/state.json"
PROGRAM = ".dhurva/dhurva.py"
LAUNCHER = ".local/bin/dhurva" + (".cmd" if os.name == "nt" else "")


def fetch(url, timeout=15):
    try:
        with urlopen(url, timeout=timeout) as response:
            data = response.read(4_000_001)
    except (HTTPException, OSError) as exc:
        raise ValueError(f"Gagal mengunduh. Periksa koneksi dan coba lagi nanti. {exc}") from exc
    if len(data) > 4_000_000:
        raise ValueError("Unduhan terlalu besar")
    return data


def blob(data):
    # Match the object ID in the GitHub tree, including Git's object header.
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def source(name):
    if name == RULE:
        return True
    parts = name.split("/")
    return (len(parts) >= 3 and parts[0] == "skills" and parts[1] in SKILLS
            and all(re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", p) for p in parts))


def latest(timeout=15):
    tree = json.loads(fetch(TREE, timeout=timeout))
    files = {item["path"]: item["sha"] for item in tree["tree"]
             if item["type"] == "blob" and item["mode"] in ("100644", "100755")
             and source(item["path"])}
    required = {CLI, RULE, *(f"skills/{s}/SKILL.md" for s in SKILLS)}
    if tree["truncated"] or not required <= files.keys():
        raise ValueError("Daftar file GitHub tidak lengkap. Coba lagi nanti.")
    return files


def version(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()[:10]


def local(name):
    home = Path.home().resolve()
    path = home / name
    if path.resolve() != path.absolute() or ".." in path.parts or not path.is_relative_to(home):
        raise ValueError(f"Jalur tidak aman: {name}")
    return path


def read(path):
    return path.read_bytes() if path.exists() else None


def write(path, data):
    if data is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        tmp = Path(temp.name)
        try:
            temp.write(data)
            temp.close()
            if path == local(LAUNCHER):
                tmp.chmod(0o700)
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def commit(changes, original=None):
    backups = {}
    try:
        for path, data in changes.items():
            old = read(path)
            if original is not None and original[path] != old:
                raise OSError(f"File berubah selama proses: {path}. Periksa lalu coba lagi.")
            if data != old:
                write(path, data)
                backups[path] = old
    except OSError:
        for path, old in reversed(backups.items()):
            write(path, old)
        raise


def launcher():
    if os.name == "nt":
        return b'@"python" -I "%~dp0..\\..\\.dhurva\\dhurva.py" %*\r\n'
    return b'#!/bin/sh\nexec python3 -I "$HOME/.dhurva/dhurva.py" "$@"\n'


def destinations(files, targets):
    paths = {PROGRAM: CLI, LAUNCHER: None}
    for target in targets:
        rule = AGENTS[target]
        for key in files:
            if not source(key):
                raise ValueError("Daftar file lokal rusak")
            name = rule if key == RULE else (Path(rule).parent / key).as_posix()
            paths[name] = key
    return paths


def encode(state):
    return json.dumps(state, indent=2, sort_keys=True).encode()


def sync(state, files, targets):
    original = {local(STATE): encode(state) if state else None}
    previous = state.get("owned", {})
    owned, changes, pending = {}, {}, {}
    preserved = set(state.get("preserved", []))
    planned = destinations(files, targets)
    old_paths = destinations(state.get("files", {}), state.get("targets", []))
    if not previous.keys() <= old_paths.keys():
        raise ValueError("Inventaris lokal rusak")
    for name in sorted(planned.keys() | previous.keys()):
        path = local(name)
        data = read(path)
        original[path] = data
        current = blob(data) if data is not None else None
        key = planned.get(name)
        expected = files[key] if key else blob(launcher())
        if name in previous and current not in (None, previous[name]):
            raise ValueError(f"Konflik {path}. Cadangkan perubahan dan pulihkan file asli.")
        if name not in planned:
            if name not in preserved:
                changes[path] = None
            preserved.discard(name)
            continue
        if name not in previous and current is not None:
            if key == RULE:
                print(f"[KEEP] {path}")
                continue
            if current != expected or name in (PROGRAM, LAUNCHER):
                raise ValueError(f"File sudah ada: {path}. Pindahkan ke cadangan dahulu.")
            preserved.add(name)
        owned[name] = expected
        if current == expected:
            continue
        if key is None:
            changes[path] = launcher()
        else:
            pending.setdefault(key, []).append(path)

    def download(key):
        payload = fetch(RAW + key)
        if blob(payload) != files[key]:
            raise ValueError(f"Unduhan tidak cocok: {key}. Coba lagi nanti.")
        return payload

    with ThreadPoolExecutor(max_workers=4) as pool:
        for key, payload in zip(pending, pool.map(download, pending)):
            for path in pending[key]:
                changes[path] = payload
    changes[local(STATE)] = encode(dict(files=files, targets=targets, owned=owned,
                                       preserved=sorted(preserved), checked=time.time()))
    commit(changes, original)
    print(f"Dhurva {version(files)} | {', '.join(targets)} | {len(pending)} file diunduh")


def check(state, automatic):
    now = time.time()
    if automatic and 0 <= now - state["checked"] < 86400:
        return
    if automatic:
        state["checked"] = now
        write(local(STATE), encode(state))
    new = latest(timeout=2 if automatic else 15)
    if new != state["files"]:
        print(f"Versi baru {version(new)} tersedia. Jalankan dhurva update")
    elif not automatic:
        print("Dhurva sudah terbaru.")


def uninstall(state):
    if input("Hapus file terkelola Dhurva? [y/N] ").strip().lower() != "y":
        print("Dibatalkan.")
        return
    changes = {}
    original = {local(STATE): encode(state)}
    for name in destinations(state["files"], state["targets"]):
        path = local(name)
        data = read(path)
        if data is None:
            continue
        if name not in state.get("preserved", []) and blob(data) == state["owned"].get(name):
            changes[path] = None
            original[path] = data
        else:
            print(f"[KEEP] {path}")
    changes[local(STATE)] = None
    commit(changes, original)
    print("Dhurva dihapus.")


def run(args):
    path = local(STATE)
    action = args.action
    if action == "install":
        if path.exists():
            raise ValueError("Sudah terpasang. Gunakan dhurva update atau dhurva add.")
        target = args.target
        if not target:
            options = [*AGENTS, "all"]
            for i, option in enumerate(options, 1):
                print(f"{i}. {option}")
            choice = input("Pilih agent [Enter untuk batal] ").strip()
            if not choice:
                return 0
            if choice not in ("1", "2", "3", "4"):
                raise ValueError("Pilihan tidak valid")
            target = options[int(choice) - 1]
        sync({}, latest(), list(AGENTS) if target == "all" else [target])
        print(f"Launcher: {local(LAUNCHER)}")
        return 0
    if not path.exists():
        raise ValueError("Dhurva belum terpasang. Ikuti petunjuk instalasi di README.")
    state = json.loads(path.read_bytes())
    files, targets = state["files"], state["targets"]
    if action == "uninstall":
        uninstall(state)
    elif action == "update":
        if args.check:
            check(state, False)
        else:
            sync(state, latest(), targets)
    elif action == "add":
        if args.target in targets:
            print(f"{args.target} sudah terpasang.")
        else:
            if latest() != files:
                raise ValueError("Jalankan dhurva update dahulu.")
            sync(state, files, targets + [args.target])
    else:
        print(f"Dhurva {version(files)} | {', '.join(targets)}")
        issues = 0
        if action == "doctor":
            for name in destinations(files, targets):
                data = read(local(name))
                expected = state["owned"].get(name)
                if data is None or (expected and blob(data) != expected):
                    print(f"[PERIKSA] {name}")
                    issues += 1
            print(f"{issues} masalah")
        try:
            check(state, True)
        except (OSError, HTTPException, ValueError, KeyError, TypeError):
            pass  # Notifications must never block local commands.
        return int(bool(issues))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="dhurva")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("install").add_argument("target", nargs="?", choices=[*AGENTS, "all"])
    commands.add_parser("add").add_argument("target", choices=list(AGENTS))
    commands.add_parser("update").add_argument("--check", action="store_true")
    for name in ("doctor", "version", "uninstall"):
        commands.add_parser(name)
    try:
        return run(parser.parse_args(argv))
    except (OSError, HTTPException, ValueError, KeyError, TypeError, EOFError) as exc:
        print(f"Dhurva: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
