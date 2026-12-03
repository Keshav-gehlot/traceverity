from pathlib import Path

from traceverity.audit import parse_log
from traceverity.differential import Verdict, compare, project
from traceverity.gate import loss_gate

FIX = Path(__file__).parent / "fixtures"


def load(name):
    events, bad = parse_log((FIX / name).read_text())
    return events, loss_gate(events, 0, 0, unparsed_lines=len(bad))


def test_denied_open_is_distinguished_and_diff_names_the_cause():
    (a, ga), (b, gb) = load("open_ok.log"), load("open_denied.log")
    r = compare(a, b, outcomes_differ=True, gate_a=ga, gate_b=gb)
    assert r.verdict is Verdict.DISTINGUISHED
    assert any("success=yes" in o and "exit=3" in o for o in r.only_in_a)
    assert any("success=no" in o and "exit=-13" in o for o in r.only_in_b)
    # volatile fields (pid, inode, serial) must not show up as differences
    assert not any("pid=" in o or "inode=" in o for o in r.only_in_a + r.only_in_b)


def test_writes_of_different_content_are_blind():
    # The oracle (content hash) says outcomes differ; audit records the same syscall.
    (a, ga), (b, gb) = load("write_a.log"), load("write_b.log")
    assert compare(a, b, outcomes_differ=True, gate_a=ga, gate_b=gb).verdict is Verdict.BLIND


def test_same_outcome_is_not_applicable():
    (a, ga), (b, gb) = load("write_a.log"), load("write_b.log")
    assert compare(a, b, outcomes_differ=False, gate_a=ga, gate_b=gb).verdict is Verdict.NOT_APPLICABLE


def test_lost_events_make_verdict_inconclusive_never_blind():
    (a, _), (b, gb) = load("write_a.log"), load("write_b.log")
    lossy = loss_gate(a, lost_before=7, lost_after=9)
    r = compare(a, b, outcomes_differ=True, gate_a=lossy, gate_b=gb)
    assert r.verdict is Verdict.INCONCLUSIVE
    assert any("lost counter moved 7->9" in x for x in r.reasons)


def test_gate_requires_lost_counter_and_no_gaps():
    events, _ = parse_log("\n".join(f"type=EOE msg=audit(1.0:{s}):" for s in (1, 2, 5)))
    assert not loss_gate(events, None, 0).ok
    g = loss_gate(events, 0, 0)
    assert not g.ok and "serial gap" in g.reasons[0]
    assert loss_gate(events, 0, 0, allow_serial_gaps=True).ok
    assert not loss_gate([], 0, 0).ok
    assert not loss_gate(events, 0, 0, unparsed_lines=1, allow_serial_gaps=True).ok


def test_projection_ignores_volatile_fields_but_counts_duplicates():
    a, _ = load("write_a.log")
    p = project(a + a)
    assert sum(p.values()) == 4  # SYSCALL + PROCTITLE, twice
    assert all("pid" not in dict(o.items) for o in p)


def test_keep_types_restricts_projection():
    a, _ = load("open_ok.log")
    assert {o.rtype for o in project(a, keep_types={"PATH"})} == {"PATH"}
