"""Property tests for the paired-execution generator, over many seeds (stdlib random,
no extra dependency). The real-execution check runs actions in a temporary directory
on this machine; it checks the generator's model, not any audit telemetry."""
import os
import stat
from collections import Counter

import pytest

from traceverity.generate import KINDS, MODES, Action, execute, generate_pair, model_run

SEEDS = range(300)


def snapshot(root):
    out = []
    for n in sorted(os.listdir(root)):
        p = os.path.join(root, n)
        with open(p) as f:
            out.append((n, f.read(), stat.S_IMODE(os.stat(p).st_mode)))
    return tuple(out)


def diff_fields(a, b):
    return [f for f in ("kind", "path", "arg") if getattr(a, f) != getattr(b, f)]


def test_deterministic_in_seed():
    assert generate_pair(7) == generate_pair(7)
    assert len({generate_pair(s).steps for s in range(20)}) > 15


@pytest.mark.parametrize("max_diff", [1, 3])
def test_both_act_same_kind_and_differ_in_one_argument(max_diff):
    for s in SEEDS:
        p = generate_pair(s, max_diff=max_diff)
        names = {n for n, _ in p.setup} | {"new"}
        differing = 0
        for a, b in p.steps:
            assert isinstance(a, Action) and a.kind == b.kind in KINDS
            for x in (a, b):                       # stays inside the sandbox namespace
                assert x.path in names
                if x.kind == "rename":
                    assert x.arg in names
                if x.kind == "chmod":
                    assert x.arg in MODES
            d = diff_fields(a, b)
            assert len(d) <= 1 and "kind" not in d
            differing += bool(d)
        assert 1 <= differing <= max_diff


def test_model_outcomes_differ():
    for s in SEEDS:
        p = generate_pair(s)
        assert model_run(p.setup, p.run(0))[0] != model_run(p.setup, p.run(1))[0]


def test_model_matches_real_execution(tmp_path):
    for s in range(150):
        p = generate_pair(s, n_steps=8)
        for side in (0, 1):
            root = tmp_path / f"{s}-{side}"
            root.mkdir()
            errs = execute(p.setup, p.run(side), str(root))
            assert (snapshot(root), errs) == model_run(p.setup, p.run(side)), (s, side)


def test_kinds_filter_and_coverage():
    seen = Counter(a.kind for s in SEEDS for a, _ in generate_pair(s).steps)
    assert set(seen) == set(KINDS)
    only = {a.kind for s in SEEDS for st in generate_pair(s, kinds=("write",)).steps for a in st}
    assert only == {"write"}


def test_bad_arguments():
    with pytest.raises(ValueError):
        generate_pair(0, n_steps=2, max_diff=3)
    with pytest.raises(RuntimeError):   # unlink of the absent name only: never differs
        generate_pair(0, n_files=0, kinds=("unlink",), max_tries=20)
