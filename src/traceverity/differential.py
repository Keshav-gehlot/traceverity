"""Paired-execution differential check (the 2-safety question).

Two executions A and B both act, and an *independent* oracle says whether their real
outcomes differ (e.g. file contents hashed outside the audited system). The telemetry
is *diagnosable* for this pair if the projected observations differ whenever the
outcomes differ. If outcomes differ but observations are equal, the pair is a
counterexample: an investigator reading the telemetry could not tell what happened.

Observations are projected so run-specific noise (timestamps, serials, pids, inode
numbers) cannot make two runs look different by accident.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from enum import Enum

from .audit import Event
from .gate import GateResult

# Fields that change between otherwise identical runs; ignored by default.
VOLATILE = frozenset({
    "pid", "ppid", "ses", "inode", "dev", "a0", "a1", "a2", "a3", "items", "tty",
    "proctitle", "msg", "item", "auid", "fsuid", "egid", "sgid", "fsgid", "gid",
    "euid", "suid", "rdev", "ouid", "ogid", "mode", "cap_fp", "cap_fi", "cap_fe",
    "cap_fver", "cap_frootid", "cap_fe", "subj", "obj", "ino",
})


class Verdict(str, Enum):
    DISTINGUISHED = "distinguished"      # outcomes differ and telemetry shows it
    BLIND = "blind"                      # outcomes differ, telemetry identical: counterexample
    INCONCLUSIVE = "inconclusive"        # a capture failed the loss gate
    NOT_APPLICABLE = "not_applicable"    # oracle says outcomes are the same


@dataclass(frozen=True)
class Observation:
    rtype: str
    items: tuple

    def __str__(self) -> str:
        return self.rtype + "(" + ", ".join(f"{k}={v}" for k, v in self.items) + ")"


def project(events: list[Event], volatile=VOLATILE, keep_types=None) -> Counter:
    """Multiset of observations, one per record, without volatile fields."""
    obs = Counter()
    for ev in events:
        for rec in ev.records:
            if keep_types is not None and rec.type not in keep_types:
                continue
            items = tuple(sorted((k, v) for k, v in rec.fields.items() if k not in volatile))
            obs[Observation(rec.type, items)] += 1
    return obs


@dataclass
class PairResult:
    verdict: Verdict
    only_in_a: list = field(default_factory=list)
    only_in_b: list = field(default_factory=list)
    reasons: tuple = ()


def compare(events_a: list[Event], events_b: list[Event], outcomes_differ: bool,
            gate_a: GateResult, gate_b: GateResult, **project_kw) -> PairResult:
    if not gate_a.ok or not gate_b.ok:
        reasons = tuple(f"A: {r}" for r in gate_a.reasons) + tuple(f"B: {r}" for r in gate_b.reasons)
        return PairResult(Verdict.INCONCLUSIVE, reasons=reasons)
    if not outcomes_differ:
        return PairResult(Verdict.NOT_APPLICABLE)
    pa, pb = project(events_a, **project_kw), project(events_b, **project_kw)
    only_a = sorted(map(str, (pa - pb).elements()))
    only_b = sorted(map(str, (pb - pa).elements()))
    if not only_a and not only_b:
        return PairResult(Verdict.BLIND)
    return PairResult(Verdict.DISTINGUISHED, only_a, only_b)
