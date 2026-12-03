"""Event-loss gating: never judge telemetry from a capture that may have lost events."""
from __future__ import annotations

from dataclasses import dataclass

from .audit import Event, serial_gaps


@dataclass(frozen=True)
class GateResult:
    ok: bool
    reasons: tuple


def loss_gate(events: list[Event], lost_before: int | None, lost_after: int | None,
              unparsed_lines: int = 0, allow_serial_gaps: bool = False) -> GateResult:
    """Pass only if the kernel lost counter (`auditctl -s` "lost") did not move during the
    run, it was actually recorded, every line parsed, and (unless explicitly allowed,
    e.g. when other rules share the audit stream) there are no serial gaps."""
    reasons = []
    if lost_before is None or lost_after is None:
        reasons.append("kernel lost counter not recorded")
    elif lost_after != lost_before:
        reasons.append(f"kernel lost counter moved {lost_before}->{lost_after}")
    if unparsed_lines:
        reasons.append(f"{unparsed_lines} unparsed audit lines")
    if not allow_serial_gaps:
        gaps = serial_gaps(events)
        if gaps:
            reasons.append(f"{len(gaps)} serial gap(s), first {gaps[0]}")
    if not events:
        reasons.append("no events captured")
    return GateResult(not reasons, tuple(reasons))
