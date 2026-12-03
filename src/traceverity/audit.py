"""Parse raw Linux Audit logs (auditd / `ausearch --raw` format) into events.

A Linux Audit *event* is every record that shares one ``msg=audit(<sec>.<ms>:<serial>)``
stamp (SYSCALL, PATH, CWD, PROCTITLE, ..., closed by EOE). The parser groups records
into events, decodes hex-encoded string fields, and reports serial-number gaps, which
the event-loss gate (``traceverity.gate``) uses to refuse verdicts on lossy captures.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

_STAMP = re.compile(r"msg=audit\((\d+)\.(\d+):(\d+)\):\s*")
_FIELD = re.compile(r"""([A-Za-z0-9_-]+)=("(?:[^"\\]|\\.)*"|'[^']*'|\S*)""")
_HEX = re.compile(r"^(?:[0-9A-Fa-f]{2})+$")
# Fields auditd hex-encodes when the value contains spaces or control characters.
HEX_FIELDS = frozenset({"name", "comm", "exe", "cwd", "proctitle", "path", "key", "data"})


class AuditParseError(ValueError):
    pass


@dataclass(frozen=True)
class Record:
    type: str
    fields: dict


@dataclass
class Event:
    seconds: int
    millis: int
    serial: int
    records: list = field(default_factory=list)

    @property
    def types(self) -> list:
        return [r.type for r in self.records]

    def first(self, rtype: str):
        return next((r for r in self.records if r.type == rtype), None)


def _decode(key: str, raw: str) -> str:
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    if key in HEX_FIELDS and raw not in ("(null)", "") and _HEX.match(raw):
        try:
            return bytes.fromhex(raw).decode("utf-8", errors="replace")
        except ValueError:
            return raw
    return raw


def parse_record(line: str) -> tuple[tuple[int, int, int], Record]:
    line = line.strip()
    if not line.startswith("type="):
        raise AuditParseError(f"not an audit record: {line[:60]!r}")
    rtype, _, rest = line[5:].partition(" ")
    m = _STAMP.search(rest)
    if not m:
        raise AuditParseError(f"missing msg=audit(...) stamp: {line[:60]!r}")
    stamp = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
    body = rest[m.end():]
    # USER_* records nest a second key=value list inside msg='...'; flatten it.
    fields = {}
    for k, v in _FIELD.findall(body):
        if k == "msg" and v.startswith("'"):
            for k2, v2 in _FIELD.findall(v[1:-1]):
                fields.setdefault(k2, _decode(k2, v2))
        else:
            fields[k] = _decode(k, v)
    return stamp, Record(rtype, fields)


def parse_log(text: str, strict: bool = False) -> tuple[list[Event], list[str]]:
    """Return (events in serial order, lines that could not be parsed)."""
    events: dict[int, Event] = {}
    bad: list[str] = []
    for line in text.splitlines():
        if not line.strip():
            continue
        try:
            (sec, ms, serial), rec = parse_record(line)
        except AuditParseError:
            if strict:
                raise
            bad.append(line)
            continue
        ev = events.get(serial)
        if ev is None:
            ev = events[serial] = Event(sec, ms, serial)
        elif (ev.seconds, ev.millis) != (sec, ms):
            # Same serial, different time: the serial counter wrapped or logs were mixed.
            bad.append(line)
            continue
        if rec.type != "EOE":
            ev.records.append(rec)
    return sorted(events.values(), key=lambda e: e.serial), bad


def serial_gaps(events: list[Event]) -> list[tuple[int, int]]:
    """Missing serial ranges (inclusive) between consecutive events.

    The kernel assigns serials to every audit event, including ones filtered out by
    rules later, so a gap is *evidence of possible* loss, not proof; the gate combines
    it with the kernel's own lost counter.
    """
    gaps = []
    for a, b in zip(events, events[1:]):
        if b.serial > a.serial + 1:
            gaps.append((a.serial + 1, b.serial - 1))
    return gaps
