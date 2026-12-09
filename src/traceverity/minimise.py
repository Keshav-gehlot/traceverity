"""Counterexample minimiser: delta debugging (ddmin) over a paired program.

A paired program is a list of steps. Each step is whatever the generator emits for
one position of the two runs (typically an ``(action_a, action_b)`` tuple; equal
actions mean both runs do the same thing there). Given a pair whose verdict is
BLIND, ``minimise_pair`` removes steps while the pair stays BLIND and returns a
1-minimal list: removing any single remaining step makes it no longer BLIND.

Only BLIND counts as "still failing". A candidate that comes back INCONCLUSIVE
(a capture failed the loss gate), NOT_APPLICABLE or DISTINGUISHED is rejected, so a
lossy capture can never shrink a counterexample. Step order is preserved.

Algorithm: Zeller and Hildebrandt, "Simplifying and isolating failure-inducing
input", IEEE TSE 28(2), 2002 (ddmin with subset and complement tests).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Sequence, TypeVar

from .differential import PairResult, Verdict

T = TypeVar("T")


@dataclass
class MinimiseResult:
    steps: list
    tests_run: int       # distinct candidate lists evaluated (cache hits not counted)
    original_len: int


def ddmin(items: Sequence[T], fails: Callable[[list[T]], bool]) -> tuple[list[T], int]:
    """Return (a 1-minimal failing sub-list of ``items``, number of distinct tests run).

    ``fails(candidate)`` must return True when the failure is still present.
    Raises ValueError if ``items`` itself does not fail.
    """
    items = list(items)
    cache: dict[tuple, bool] = {}

    def test(idx: tuple) -> bool:
        if idx not in cache:
            cache[idx] = bool(fails([items[i] for i in idx]))
        return cache[idx]

    cur = tuple(range(len(items)))
    if not test(cur):
        raise ValueError("the full paired program is not a counterexample; nothing to minimise")
    n = 2
    while len(cur) >= 2:
        size = -(-len(cur) // n)  # ceil
        parts = [cur[i:i + size] for i in range(0, len(cur), size)]
        for part in parts:                       # reduce to a subset
            if test(part):
                cur, n = part, 2
                break
        else:
            for i in range(len(parts)):          # reduce to a complement
                comp = tuple(x for j, p in enumerate(parts) if j != i for x in p)
                if test(comp):
                    cur, n = comp, max(n - 1, 2)
                    break
            else:
                if n >= len(cur):                # finest granularity reached: 1-minimal
                    break
                n = min(2 * n, len(cur))
    return [items[i] for i in cur], len(cache)


def minimise_pair(steps: Sequence, run_pair: Callable[[list], PairResult]) -> MinimiseResult:
    """Shrink a BLIND paired program. ``run_pair`` executes (or simulates) both runs
    for the given steps, gates both captures, consults the oracle, and returns
    ``differential.compare``'s result."""
    small, n_tests = ddmin(steps, lambda cand: run_pair(cand).verdict is Verdict.BLIND)
    return MinimiseResult(small, n_tests, len(steps))
