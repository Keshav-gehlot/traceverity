"""Tests for the independent outcome oracle. File-system work happens in temporary
directories on this machine; audit events are synthetic (labelled synthetic)."""
import ast
import os
import pathlib

from traceverity import oracle
from traceverity.audit import Event, Record
from traceverity.differential import Verdict, compare
from traceverity.gate import GateResult
from traceverity.generate import execute, generate_pair, model_run
from traceverity.oracle import oracle_contamination, outcomes_differ, snapshot, snapshot_isolated

OK = GateResult(True, ())


def make(root, files):
    root.mkdir()
    for n, (c, m) in files.items():
        (root / n).write_text(c)
        os.chmod(root / n, m)
    return str(root)


def test_snapshot_sees_content_mode_name_and_symlink_target(tmp_path):
    base = {"a": ("x", 0o600), "b": ("y", 0o644)}
    s0 = snapshot(make(tmp_path / "0", base))
    assert s0 == snapshot(make(tmp_path / "1", base))                      # same outcome
    assert s0 != snapshot(make(tmp_path / "2", {**base, "a": ("z", 0o600)}))  # content
    assert s0 != snapshot(make(tmp_path / "3", {**base, "a": ("x", 0o640)}))  # mode
    assert s0 != snapshot(make(tmp_path / "4", {"c": base["a"], "b": base["b"]}))  # name
    for i, tgt in ((5, "a"), (6, "b")):
        r = make(tmp_path / str(i), base)
        os.symlink(tgt, os.path.join(r, "l"))
    assert snapshot(str(tmp_path / "5")) != snapshot(str(tmp_path / "6"))  # target, not followed


def test_snapshot_is_read_only_and_repeatable(tmp_path):
    r = make(tmp_path / "r", {"a": ("x", 0o600)})
    assert snapshot(r) == snapshot(r)
    assert (tmp_path / "r" / "a").read_text() == "x"


def test_isolated_snapshot_runs_in_another_process(tmp_path):
    r = make(tmp_path / "r", {"a": ("x", 0o600), "b": ("", 0o664)})
    snap, pid = snapshot_isolated(r)
    assert snap == snapshot(r) and pid != os.getpid()


def test_oracle_does_not_import_the_telemetry_side():
    tree = ast.parse(pathlib.Path(oracle.__file__).read_text())
    mods = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    mods |= {f"{'.' * n.level}{n.module or ''}" for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    assert not any(t in m for m in mods for t in ("audit", "gate", "differential", "generate"))


def test_oracle_measures_reality_not_the_generator_model(tmp_path):
    p = generate_pair(3)
    roots = []
    for side in (0, 1):
        roots.append(str(tmp_path / str(side)))
        os.mkdir(roots[-1])
        execute(p.setup, p.run(side), roots[-1])
    assert outcomes_differ(snapshot(roots[0]), snapshot(roots[1]))
    # make reality diverge from the model: copy A's real state over B's
    for n in os.listdir(roots[1]):
        os.unlink(os.path.join(roots[1], n))
    for n in os.listdir(roots[0]):
        src, dst = os.path.join(roots[0], n), os.path.join(roots[1], n)
        pathlib.Path(dst).write_bytes(pathlib.Path(src).read_bytes())
        os.chmod(dst, os.stat(src).st_mode)
    assert model_run(p.setup, p.run(0))[0] != model_run(p.setup, p.run(1))[0]  # model still says differ
    assert not outcomes_differ(snapshot(roots[0]), snapshot(roots[1]))          # oracle follows reality


def ev(serial, pid, ppid, name):
    return Event(1, 0, serial, [Record("SYSCALL", {"syscall": "openat", "pid": pid, "ppid": ppid}),
                                Record("PATH", {"name": name})])


def test_verdict_combines_oracle_and_telemetry_independently():
    same = [ev(1, "10", "1", "f0")]
    other = [ev(1, "11", "1", "f1")]
    # identical telemetry, oracle says different -> BLIND
    assert compare(same, same, outcomes_differ(("x",), ("y",)), OK, OK).verdict is Verdict.BLIND
    # different telemetry, oracle says same -> NOT_APPLICABLE (telemetry cannot vote)
    assert compare(same, other, outcomes_differ(("x",), ("x",)), OK, OK).verdict is Verdict.NOT_APPLICABLE


def test_contamination_flags_oracle_pid_and_children_only():
    events = [ev(1, "100", "1", "f0"), ev(2, "4242", "1", "f0"), ev(3, "4300", "4242", "f1")]
    assert [e.serial for e in oracle_contamination(events, [4242])] == [2, 3]
    assert oracle_contamination(events, [9999]) == []
