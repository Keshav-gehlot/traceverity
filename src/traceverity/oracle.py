"""Independent outcome oracle.

Says whether two runs reached different outcomes by hashing the affected objects
directly (content SHA-256, mode, object type, symlink target), not from telemetry
and not from the generator's model. Independence rules:

* This module reads only the file system. It must not import the telemetry side
  (``audit``, ``gate``, ``differential``); a test enforces this.
* ``snapshot_isolated`` takes the snapshot in a fresh interpreter started by the
  harness, i.e. a sibling of the workload, not a descendant of it, after the workload
  has exited. Its pid is returned so the collector can exclude it.
* ``oracle_contamination`` lists captured events whose pid or ppid belongs to an
  oracle process. If any exist the capture mixed oracle and workload activity, and
  the harness must treat the pair as INCONCLUSIVE.
"""
from __future__ import annotations

import hashlib
import json
import os
import stat
import subprocess
import sys


def snapshot(root: str) -> tuple:
    """Sorted tuple of (relative path, type, mode, digest) for everything under ``root``.
    Symlinks are recorded by target and never followed. ``root`` itself is excluded."""
    out = []
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        for name in dirnames + filenames:
            p = os.path.join(dirpath, name)
            st = os.lstat(p)
            rel = os.path.relpath(p, root)
            if stat.S_ISLNK(st.st_mode):
                out.append((rel, "l", 0, os.readlink(p)))
            elif stat.S_ISDIR(st.st_mode):
                out.append((rel, "d", stat.S_IMODE(st.st_mode), ""))
            elif stat.S_ISREG(st.st_mode):
                h = hashlib.sha256()
                with open(p, "rb") as f:
                    for chunk in iter(lambda: f.read(1 << 16), b""):
                        h.update(chunk)
                out.append((rel, "f", stat.S_IMODE(st.st_mode), h.hexdigest()))
            else:  # ponytail: fifos/sockets/devices recorded by type only; the generator makes none
                out.append((rel, "o", stat.S_IMODE(st.st_mode), ""))
    return tuple(sorted(out))


def snapshot_isolated(root: str, timeout: float = 60) -> tuple[tuple, int]:
    """Run ``snapshot`` in a separate, isolated interpreter. Returns (snapshot, oracle pid)."""
    code = ("import json,os,sys;from traceverity.oracle import snapshot;"
            "print(json.dumps({'pid':os.getpid(),'snap':snapshot(sys.argv[1])}))")
    src = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = subprocess.run([sys.executable, "-I", "-c", f"import sys;sys.path.insert(0,{src!r});{code}", root],
                         capture_output=True, text=True, check=True, timeout=timeout,
                         env={"PATH": os.environ.get("PATH", "")})
    d = json.loads(out.stdout)
    return tuple(tuple(x) for x in d["snap"]), d["pid"]


def outcomes_differ(snap_a: tuple, snap_b: tuple) -> bool:
    return snap_a != snap_b


def oracle_contamination(events, oracle_pids) -> list:
    """Captured events whose SYSCALL record has pid or ppid in ``oracle_pids``."""
    pids = {str(p) for p in oracle_pids}
    bad = []
    for ev in events:
        sc = ev.first("SYSCALL")
        if sc is not None and (sc.fields.get("pid") in pids or sc.fields.get("ppid") in pids):
            bad.append(ev)
    return bad
