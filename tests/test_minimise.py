"""Tests for the ddmin counterexample minimiser on synthetic paired programs.

Synthetic model (labelled synthetic, not a capture): each step is (action_a, action_b).
The oracle says outcomes differ if any step's two actions differ. The "telemetry"
records every action except the payload of a write, so a pair whose only difference
is write content is BLIND; a difference in path or kind is DISTINGUISHED.
"""
import itertools

import pytest

from traceverity.differential import PairResult, Verdict
from traceverity.minimise import ddmin, minimise_pair

SAME = lambda a: (a, a)  # noqa: E731  both runs perform the same action


def telemetry(actions):
    # writes are logged without their payload, everything else in full
    return [(k, p) if k == "write" else (k, p, x) for k, p, x in actions]


def simulate(steps, lossy=lambda steps: False):
    if lossy(steps):
        return PairResult(Verdict.INCONCLUSIVE, reasons=("A: lost events",))
    a = [s[0] for s in steps]
    b = [s[1] for s in steps]
    if a == b:
        return PairResult(Verdict.NOT_APPLICABLE)
    if sorted(map(repr, telemetry(a))) == sorted(map(repr, telemetry(b))):
        return PairResult(Verdict.BLIND)
    return PairResult(Verdict.DISTINGUISHED, ["x"], ["y"])


def blind(steps):
    return simulate(steps).verdict is Verdict.BLIND


NOISE = [SAME(("open", f"/tmp/f{i}", "")) for i in range(6)] + [SAME(("chmod", "/tmp/f0", "600"))]
KEY = (("write", "/tmp/f3", "AAAA"), ("write", "/tmp/f3", "BBBB"))


def test_shrinks_blind_pair_to_the_single_differing_write():
    steps = NOISE[:3] + [KEY] + NOISE[3:]
    r = minimise_pair(steps, simulate)
    assert r.steps == [KEY]
    assert r.original_len == 8 and r.tests_run >= 1
    assert simulate(r.steps).verdict is Verdict.BLIND


def test_result_is_one_minimal_and_keeps_order_when_two_steps_are_needed():
    # a failure that needs two steps together (e.g. a swap of payloads between two
    # files): the predicate only fails when both writes are present
    w1 = (("write", "/a", "X"), ("write", "/a", "Y"))
    w2 = (("write", "/b", "Y"), ("write", "/b", "X"))
    steps = [NOISE[0], w1, NOISE[1], NOISE[2], w2, NOISE[3]]

    def needs_both(s):
        return w1 in s and w2 in s and blind(s)

    small, _ = ddmin(steps, needs_both)
    assert small == [w1, w2]                      # order preserved
    for i in range(len(small)):                   # 1-minimality
        assert not needs_both(small[:i] + small[i + 1:])


def test_inconclusive_candidate_is_never_accepted():
    # any candidate without the noise step NOISE[0] "loses events": the minimiser
    # must keep NOISE[0] rather than accept an INCONCLUSIVE reduction as BLIND
    steps = [NOISE[0], NOISE[1], KEY, NOISE[2]]
    lossy = lambda s: NOISE[0] not in s  # noqa: E731
    r = minimise_pair(steps, lambda s: simulate(s, lossy))
    assert r.steps == [NOISE[0], KEY]
    assert simulate(r.steps, lossy).verdict is Verdict.BLIND


def test_raises_when_full_pair_is_not_blind():
    with pytest.raises(ValueError):
        minimise_pair(NOISE, simulate)                    # NOT_APPLICABLE
    path_diff = (("write", "/a", "X"), ("write", "/b", "X"))
    with pytest.raises(ValueError):
        minimise_pair(NOISE + [path_diff], simulate)      # DISTINGUISHED


def test_duplicate_equal_steps_are_handled_by_position():
    steps = [NOISE[0], NOISE[0], KEY, NOISE[0], KEY]
    r = minimise_pair(steps, simulate)
    assert r.steps == [KEY]


def test_exhaustive_one_minimality_on_small_programs():
    # every BLIND program built from these 5 steps shrinks to a 1-minimal BLIND list
    pool = [NOISE[0], NOISE[6], KEY, (("write", "/x", "1"), ("write", "/x", "2")), NOISE[4]]
    checked = 0
    for k in range(1, len(pool) + 1):
        for combo in itertools.permutations(pool, k):
            steps = list(combo)
            if not blind(steps):
                continue
            small, n = ddmin(steps, blind)
            assert blind(small)
            assert all(not blind(small[:i] + small[i + 1:]) for i in range(len(small)))
            assert [s for s in steps if s in small] == small   # subsequence, order kept
            assert n <= 2 ** len(steps)
            checked += 1
    assert checked > 100
