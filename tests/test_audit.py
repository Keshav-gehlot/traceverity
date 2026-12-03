from pathlib import Path

import pytest

from traceverity.audit import AuditParseError, parse_log, parse_record, serial_gaps

FIX = Path(__file__).parent / "fixtures"


def test_groups_records_into_one_event_and_drops_eoe():
    events, bad = parse_log((FIX / "open_ok.log").read_text())
    assert bad == []
    assert len(events) == 1
    ev = events[0]
    assert (ev.seconds, ev.millis, ev.serial) == (1764800000, 100, 2001)
    assert ev.types == ["SYSCALL", "CWD", "PATH", "PATH", "PROCTITLE"]


def test_quoted_and_hex_fields_are_decoded():
    ev = parse_log((FIX / "open_ok.log").read_text())[0][0]
    assert ev.first("SYSCALL").fields["comm"] == "tv-writer"
    assert ev.first("PROCTITLE").fields["proctitle"] == "/opt/tv/tv-writer\x00/tmp/tv/target"
    names = [r.fields["name"] for r in ev.records if r.type == "PATH"]
    assert names == ["/tmp/tv/", "/tmp/tv/target"]


def test_hex_encoded_name_with_space():
    _, rec = parse_record('type=PATH msg=audit(1.2:3): item=0 name=2F746D702F6120622E747874 nametype=NORMAL')
    assert rec.fields["name"] == "/tmp/a b.txt"


def test_numbers_are_not_hex_decoded_outside_string_fields():
    _, rec = parse_record("type=SYSCALL msg=audit(1.2:3): syscall=257 exit=3 a0=ffffff9c")
    assert rec.fields["a0"] == "ffffff9c" and rec.fields["exit"] == "3"


def test_user_record_nested_msg_is_flattened():
    line = ("type=USER_START msg=audit(1764800002.000:6001): pid=5 uid=0 auid=1000 ses=3 "
            "msg='op=PAM:session_open acct=\"keshav\" exe=\"/usr/bin/sudo\" res=success'")
    _, rec = parse_record(line)
    assert rec.fields["op"] == "PAM:session_open" and rec.fields["res"] == "success"


@pytest.mark.parametrize("line", ["garbage", "type=SYSCALL no stamp here", ""])
def test_bad_lines_are_reported_not_silently_dropped(line):
    events, bad = parse_log(line + "\n" + (FIX / "open_ok.log").read_text())
    assert len(events) == 1
    assert bad == ([line] if line else [])


def test_strict_mode_raises():
    with pytest.raises(AuditParseError):
        parse_log("garbage", strict=True)


def test_serial_collision_with_different_time_is_flagged():
    text = (FIX / "open_ok.log").read_text() + "type=CWD msg=audit(1764800099.000:2001): cwd=\"/\"\n"
    events, bad = parse_log(text)
    assert len(bad) == 1 and len(events[0].records) == 5


def test_serial_gaps():
    text = "\n".join(f"type=EOE msg=audit(1.0:{s}):" for s in (10, 11, 14, 20))
    assert serial_gaps(parse_log(text)[0]) == [(12, 13), (15, 19)]
