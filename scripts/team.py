#!/usr/bin/env python3
"""Optional local coordination for the four V3 skills. Python 3.9+, stdlib only."""
import argparse
import contextlib
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROLES = ("developer", "tester", "reviewer")
FIELDS = ("revision", *ROLES, "approval", "baseline", "target", "checkpoint", "delivery")
EMPTY = "-"
TASK = re.compile(r"TASK-[A-Za-z0-9][A-Za-z0-9_-]{0,80}")
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,90}")
SCHEMA = "# AI Team 3"
HERE = Path(__file__).resolve().parents[1]
TEMPLATES = HERE / "references" / "templates"
if not TEMPLATES.is_dir():
    TEMPLATES = HERE / "templates"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def inside(base, path):
    """Reject paths through symbolic links, junctions or outside base."""
    base = base.resolve()
    require(path.resolve() == path and base in path.parents, "unsafe path")
    node = path
    while node != base:
        require(not node.is_symlink() and not getattr(node, "is_junction", lambda: False)(),
                "linked workspace path")
        node = node.parent
    return path


def put(path, text):
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".team-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


@contextlib.contextmanager
def locked(base):
    # The OS releases the lock on process exit. Never unlink the shared lock file.
    path = inside(base, base / ".team.lock")
    with path.open("a+b") as f:
        if f.tell() == 0:
            f.write(b"0")
            f.flush()
        f.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def init(base, adopt):
    base.mkdir(exist_ok=True)
    with locked(base):
        mark = inside(base, base / "SCHEMA-3.md")
        pending = inside(base, base / ".init-v3")
        if mark.exists():
            schema(base)
        elif not pending.exists():
            existing = [p for p in base.iterdir() if p.name != ".team.lock"]
            require(not existing or adopt, "existing workspace: reconcile legacy records before --adopt")
            put(pending, "initializing\n")
        for name, template in (("README", "PROJECT_TEAM_README"),
                               ("PROJECT_STATUS", "PROJECT_STATUS"), ("DECISIONS", "DECISIONS")):
            out = inside(base, base / (name + ".md"))
            if not out.exists():
                put(out, (TEMPLATES / (template + "_TEMPLATE.md")).read_text(encoding="utf-8"))
        for directory in ("state", "tasks", "approvals", "development", "testing", "reviews",
                          "batches", "requirements", "architecture", "issues"):
            inside(base, base / directory).mkdir(exist_ok=True)
        if not mark.exists():
            put(mark, SCHEMA + "\n")
        pending.unlink(missing_ok=True)


def schema(base):
    path = inside(base, base / "SCHEMA-3.md")
    require(path.is_file() and path.read_text(encoding="utf-8-sig").splitlines()[:1] == [SCHEMA],
            "missing or incompatible workspace, check migration")


def git(root, *args, optional=False):
    p = subprocess.run(["git", "--no-optional-locks", "-C", str(root), *args],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if optional and p.returncode == 1:
        return b""
    require(p.returncode == 0, "cannot read git " + args[0])
    return p.stdout


def snapshot(root):
    """Compare branch, base, index and actual bytes, including new and removed files."""
    h = hashlib.sha256()

    def add(data):
        h.update(len(data).to_bytes(8, "big"))
        h.update(data)

    paths = []
    add(os.fsencode(str(root)))
    if (root / ".git").exists():
        add(git(root, "symbolic-ref", "-q", "HEAD", optional=True))
        add(git(root, "rev-parse", "--verify", "-q", "HEAD", optional=True))
        select = ("--", ".", ":(exclude).ai-team/**")
        index = git(root, "ls-files", "-z", "--stage", *select)
        for record in index.split(b"\0"):
            if not record:
                continue
            meta, name = record.split(b"\t", 1)
            require(meta.endswith(b" 0"), "unmerged index")
            require(not meta.startswith(b"160000"), "submodule requires separate evidence")
            add(record)
            paths.append(name)
        paths.extend(x for x in git(root, "ls-files", "-z", "--others",
                                    "--exclude-standard", *select).split(b"\0") if x)
    else:
        require(not any((p / ".git").exists() for p in root.parents),
                "select the Git project root")
        add(b"no-git")
        def stop(error):
            raise error
        for parent, dirs, names in os.walk(root, onerror=stop):
            if Path(parent) == root and ".ai-team" in dirs:
                dirs.remove(".ai-team")
            require(".git" not in dirs and ".git" not in names, "nested repository")
            for name in dirs:
                d = Path(parent) / name
                require(d.resolve() == d, "linked directory requires separate evidence")
            paths.extend(os.fsencode((Path(parent) / n).relative_to(root).as_posix()) for n in names)
    for name in sorted(set(paths)):
        path = root / os.fsdecode(name)
        add(name)
        require(not path.is_symlink() and path.resolve() == path, "linked path requires separate evidence")
        if not path.exists():
            add(b"deleted")
            continue
        require(path.is_file(), "not a regular file")
        before = path.stat()
        add(str(before.st_mode).encode())
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                add(chunk)
        after = path.stat()
        require((before.st_mtime_ns, before.st_size) == (after.st_mtime_ns, after.st_size),
                "files changed while reading")
    return "sha256-" + h.hexdigest()


def read_header(path, name):
    head, sep, body = path.read_text(encoding="utf-8-sig").partition("\n---\n")
    lines = head.strip().splitlines()
    require(sep and lines and lines[0] == "# " + name, "invalid header: " + name)
    data = {}
    for line in lines[1:]:
        key, delim, val = line.removeprefix("- ").partition(": ")
        require(line.startswith("- ") and delim and key not in data and val.strip(), "invalid field " + name)
        data[key] = val.strip()
    return data, body


def state(base, path):
    inside(base, path)
    require(TASK.fullmatch(path.stem), "invalid task filename")
    data, history = read_header(path, path.stem)
    require(set(data) == set(FIELDS) and re.fullmatch(r"[0-9]+", data["revision"]),
            "invalid task fields")
    for role in ROLES:
        require(data[role] == EMPTY or ID.fullmatch(data[role]), "invalid owner")
    return data, history


def check_approval(base, task, decision):
    require(re.fullmatch(r"DEC-[A-Za-z0-9_-]+", decision), "approval reference required")
    path = inside(base, base / "approvals" / (decision + ".md"))
    a, _ = read_header(path, decision)
    require(a.get("status") == "APPROVED" and task in [s.strip() for s in a.get("tasks", "").split(",")]
            and all(a.get(k, EMPTY) != EMPTY for k in ("source", "scope")),
            "approval missing, invalid or revoked")


def report_ref(base, value, role):
    directory = dict(zip(ROLES, ("development", "testing", "reviews")))[role]
    require(re.fullmatch(directory + r"/[A-Za-z0-9_-]+\.md", value), "invalid report reference")
    path = inside(base, base / value)
    require(path.is_file() and path.read_text(encoding="utf-8-sig").strip(), "missing report")
    return value


def save(path, data, history, event):
    data["revision"] = str(int(data["revision"]) + 1)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    fields = "".join(f"- {k}: {data[k]}\n" for k in FIELDS)
    line = f"- r{data['revision']} {stamp} {event}\n"
    put(path, "# " + path.stem + "\n" + fields + "\n---\n" + history.rstrip() + "\n" + line)
    print(path.stem, line.strip())


def execute(root, base, args):
    folder = inside(base, base / "state")
    require(folder.is_dir(), "missing state directory")
    records = {p.stem: state(base, p) for p in folder.glob("*.md")}
    active = [(task, role) for task, (s, _) in records.items() for role in ROLES if s[role] != EMPTY]
    if len(active) > 1:
        require(len({t for t, _ in active}) == 1 and not any(r == "developer" for _, r in active),
                "conflicting claims in workspace")
    cmd, task, role, owner = args.action, args.task, args.role, args.owner
    if cmd == "check":
        for key, (s, _) in sorted(records.items()):
            print(key, "r" + s["revision"], *(f"{role}={s[role]}" for role in ROLES),
                  "target=" + s["target"], "checkpoint=" + s["checkpoint"])
        return
    require(task and TASK.fullmatch(task), "task must be TASK-<id>")
    path = inside(base, folder / (task + ".md"))
    if cmd == "new":
        require(not path.exists(), "record already exists")
        require(inside(base, base / "tasks" / path.name).is_file(), "write the task brief first")
        text = (TEMPLATES / "STATE_TEMPLATE.md").read_text(encoding="utf-8")
        put(path, text.replace("# TASK-001\n", "# " + task + "\n", 1))
        print(task, "r0")
        return
    require(task in records, "unknown task")
    s, history = records[task]
    require(args.rev == int(s["revision"]), "revision changed: reread the task")
    if cmd == "pin":
        require(not active and s["revision"] == "0" and s["target"] == EMPTY,
                "only a new idle record can capture an independent or batch target")
        version = snapshot(root)
        require(not args.expected or args.expected == version, "unexpected version")
        s["target"] = version
        save(path, s, history, "pin " + version)
        return
    require(role and owner and ID.fullmatch(owner), "role and unique session owner required")
    dev = role == "developer"
    event = f"{cmd} {role} {owner}"
    if cmd == "cancel":
        require(s[role] == owner and args.stopped, "verify prior owner stopped before cancel")
        s[role] = EMPTY
        if dev:
            s["target"] = "INCOMPLETE"
        save(path, s, history, event + " not verified")
        return
    version = snapshot(root)
    if cmd == "claim":
        require(not args.expected or version == args.expected, "unexpected version")
        require(inside(base, base / "tasks" / path.name).is_file(), "missing task brief")
        require(s[role] == EMPTY, "already claimed, verify owner and resume")
        if dev:
            require(not active, "workspace busy")
            check_approval(base, task, args.approval)
            s.update(approval=args.approval, baseline=version, checkpoint=version,
                     target="INCOMPLETE", delivery=EMPTY)
            event += " " + args.approval
        else:
            require(all(t == task and r != "developer" for t, r in active), "workspace busy")
            require(s["target"] in (EMPTY, version), "target changed or incomplete")
            s["target"] = version
        s[role] = owner
    else:
        require(s[role] == owner, "different owner")
        if dev:
            check_approval(base, task, s["approval"])
        if cmd == "resume":
            require(version == s["checkpoint" if dev else "target"], "changed since checkpoint")
            print("same owner and version", version)
            return
        if cmd == "checkpoint":
            require(dev and args.reconciled, "review changes before recording checkpoint")
            s["checkpoint"] = version
        if cmd == "finish":
            report = report_ref(base, args.report, role)
            require(version == s["checkpoint" if dev else "target"], "version changed, recheck")
            if dev:
                s.update(delivery=report, target=version)
            s[role] = EMPTY
            event += " " + report
    save(path, s, history, event + " " + version)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "new", "pin", "check", "snapshot", "claim", "resume",
                                           "checkpoint", "finish", "cancel"))
    parser.add_argument("task", nargs="?")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--adopt", action="store_true")
    parser.add_argument("--rev", type=int)
    parser.add_argument("--expected", help="expected snapshot for pin or claim")
    parser.add_argument("--role", choices=ROLES)
    parser.add_argument("--owner")
    parser.add_argument("--approval", default=EMPTY)
    parser.add_argument("--report", default="")
    parser.add_argument("--reconciled", action="store_true")
    parser.add_argument("--stopped", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    require(root.is_dir(), "project directory required")
    base = inside(root, root / ".ai-team")
    if args.action == "init":
        init(base, args.adopt)
    elif args.action == "snapshot":
        print(snapshot(root))
    else:
        schema(base)
        with locked(base):
            execute(root, base, args)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit("STOP: " + str(exc))
