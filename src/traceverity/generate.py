"""Paired-execution generator for file-system actions (spec: docs/GENERATOR_SPEC.md).

A paired program is a setup (identical in both runs, done before auditing starts) and a
list of steps ``(action_a, action_b)``. In every step both runs issue a syscall of the
same kind; in differing steps exactly one argument differs. The generator keeps a pair
only if its *model* says the final sandbox states differ.

The model below is the generator's expectation, used to pick pairs. It is NOT the
outcome oracle (task 4): verdicts must use states measured outside the audited
process tree, never this prediction.
"""
from __future__ import annotations

import errno
import os
import random
from dataclasses import dataclass, replace

KINDS = ("open", "write", "rename", "unlink", "chmod")
MODES = (0o600, 0o640, 0o644, 0o664)   # all owner rw, so results do not depend on uid
CREATE_MODE = 0o600                     # assumes the umask does not clear owner rw bits
PAYLOADS = ("A", "B", "CC", "DDDD", "")


@dataclass(frozen=True)
class Action:
    kind: str
    path: str
    arg: object = None   # open: create flag (bool); write: payload (str); rename: dst; chmod: mode


@dataclass(frozen=True)
class PairedProgram:
    seed: int
    setup: tuple          # ((name, content), ...) created with CREATE_MODE in both runs
    steps: tuple          # ((action_a, action_b), ...)

    def run(self, side: int) -> list[Action]:
        return [s[side] for s in self.steps]


# ---- model -----------------------------------------------------------------------

def apply(state: dict, a: Action) -> int:
    """Apply ``a`` to ``state`` ({name: (content, mode)}) in place; return 0 or an errno."""
    if a.kind == "open":
        if a.path not in state:
            if not a.arg:
                return errno.ENOENT
            state[a.path] = ("", CREATE_MODE)
        return 0
    if a.path not in state:
        return errno.ENOENT
    if a.kind == "write":
        state[a.path] = (a.arg, state[a.path][1])
    elif a.kind == "chmod":
        state[a.path] = (state[a.path][0], a.arg)
    elif a.kind == "unlink":
        del state[a.path]
    elif a.kind == "rename":
        if a.arg != a.path:
            state[a.arg] = state.pop(a.path)
    else:
        raise ValueError(f"unknown action kind {a.kind!r}")
    return 0


def model_run(setup, actions) -> tuple[tuple, list[int]]:
    """Return (final state as a sorted tuple, per-step errnos) predicted by the model."""
    state = {n: (c, CREATE_MODE) for n, c in setup}
    errs = [apply(state, a) for a in actions]
    return tuple(sorted((n, c, m) for n, (c, m) in state.items())), errs


# ---- generator -------------------------------------------------------------------

def _arg(rng, kind, names):
    return {"open": lambda: rng.random() < 0.5, "write": lambda: rng.choice(PAYLOADS),
            "rename": lambda: rng.choice(names), "chmod": lambda: rng.choice(MODES),
            "unlink": lambda: None}[kind]()


def _mutate(rng, a: Action, names) -> Action:
    """Change exactly one field of ``a`` (path, or arg when the kind has one). Returns
    ``a`` unchanged if no different value turns up (the pair is then rejected or the
    step stays equal)."""
    f = rng.choice(["path"] if a.kind == "unlink" else ["path", "arg"])
    for _ in range(50):  # ponytail: bounded retry, enumerate the alternatives if this ever bites
        new = replace(a, **{f: rng.choice(names) if f == "path" else _arg(rng, a.kind, names)})
        if new != a:
            return new
    return a


def generate_pair(seed: int, n_steps: int = 6, n_files: int = 3, kinds=KINDS,
                  max_diff: int = 1, max_tries: int = 1000) -> PairedProgram:
    """Deterministic in ``seed``. ``n_files`` files exist after setup; one more name
    (``new``) does not, so creates and renames to a fresh name are possible."""
    if not 1 <= max_diff <= n_steps:
        raise ValueError("need 1 <= max_diff <= n_steps")
    rng = random.Random(seed)
    names = [f"f{i}" for i in range(n_files)] + ["new"]
    setup = tuple((n, f"init-{n}") for n in names[:-1])
    for _ in range(max_tries):
        base = [Action(k, rng.choice(names), None) for k in (rng.choice(kinds) for _ in range(n_steps))]
        base = [replace(a, arg=_arg(rng, a.kind, names)) for a in base]
        other = list(base)
        for i in rng.sample(range(n_steps), rng.randint(1, max_diff)):
            other[i] = _mutate(rng, base[i], names)
        if model_run(setup, base)[0] != model_run(setup, other)[0]:
            return PairedProgram(seed, setup, tuple(zip(base, other)))
    raise RuntimeError(f"no outcome-differing pair in {max_tries} tries (seed {seed})")


# ---- executor (runs one side for real inside ``root``) ---------------------------

def execute(setup, actions, root: str) -> list[int]:
    """Create the setup files in the empty directory ``root``, then perform the actions
    there with real syscalls. Returns per-step errnos (0 on success)."""
    for n, c in setup:
        fd = os.open(os.path.join(root, n), os.O_WRONLY | os.O_CREAT | os.O_EXCL, CREATE_MODE)
        os.write(fd, c.encode())
        os.close(fd)
    errs = []
    for a in actions:
        p = os.path.join(root, a.path)
        try:
            if a.kind == "open":
                os.close(os.open(p, os.O_RDONLY | (os.O_CREAT if a.arg else 0), CREATE_MODE))
            elif a.kind == "write":
                fd = os.open(p, os.O_WRONLY | os.O_TRUNC)
                os.write(fd, a.arg.encode())
                os.close(fd)
            elif a.kind == "rename":
                os.rename(p, os.path.join(root, a.arg))
            elif a.kind == "unlink":
                os.unlink(p)
            elif a.kind == "chmod":
                os.chmod(p, a.arg)
            errs.append(0)
        except OSError as e:
            errs.append(e.errno)
    return errs
