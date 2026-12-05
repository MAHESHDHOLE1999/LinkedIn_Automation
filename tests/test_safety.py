'''
Tests for modules/safety.py: the persistent daily cap, security-check detection and the
layout check. No browser needed - the driver is a tiny fake.

License: MIT  (https://opensource.org/license/mit)
'''

import json

from modules import safety


def test_daily_count_persists_and_caps(tmp_path):
    path = str(tmp_path / "state.json")
    assert safety.applications_today(path) == 0
    assert not safety.daily_cap_reached(2, path)
    safety.record_application(path)
    assert not safety.daily_cap_reached(2, path)
    safety.record_application(path)
    assert safety.daily_cap_reached(2, path)


def test_zero_cap_means_unlimited(tmp_path):
    path = str(tmp_path / "state.json")
    for _ in range(5):
        safety.record_application(path)
    assert not safety.daily_cap_reached(0, path)


def test_count_resets_on_a_new_day(tmp_path):
    path = tmp_path / "state.json"
    path.write_text(json.dumps({"date": "2000-01-01", "count": 99}), encoding="utf-8")
    assert safety.applications_today(str(path)) == 0


def test_corrupt_state_file_counts_as_zero(tmp_path):
    path = tmp_path / "state.json"
    path.write_text("not json", encoding="utf-8")
    assert safety.applications_today(str(path)) == 0


def test_looks_blocked_by_url_and_text():
    assert safety.looks_blocked("https://www.linkedin.com/checkpoint/challenge/abc")
    assert safety.looks_blocked("https://www.linkedin.com/jobs", "Let's do a quick security check")
    assert not safety.looks_blocked("https://www.linkedin.com/jobs/search/", "Software Engineer - Acme")


class _Body:
    def __init__(self, text): self.text = text


class _FakeDriver:
    def __init__(self, url="https://www.linkedin.com/jobs/", text="", present=()):
        self.current_url, self._text, self._present = url, text, present

    def find_element(self, by, value): return _Body(self._text)

    def find_elements(self, by, value): return [object()] if value in self._present else []


def test_block_detected_uses_live_driver():
    assert safety.block_detected(_FakeDriver(url="https://www.linkedin.com/checkpoint/x"))
    assert not safety.block_detected(_FakeDriver())


def test_layout_ok_when_either_landmark_is_present():
    assert safety.layout_ok(_FakeDriver(present=("cards",)), "cards", "filters", timeout=0)
    assert safety.layout_ok(_FakeDriver(present=("filters",)), "cards", "filters", timeout=0)


def test_layout_not_ok_when_both_missing():
    assert not safety.layout_ok(_FakeDriver(), "cards", "filters", timeout=0)
