'''
A run that ends with "0 applied" must say why: runAiBot records a stop reason and the
summary prints it. Also checks the shipped default applies to both Easy Apply and
external "Apply" jobs.

License: MIT  (https://opensource.org/license/mit)
'''

import sys
import types

import pytest


@pytest.fixture
def bot(monkeypatch):
    '''Import runAiBot with a stubbed browser session, and reset its stop reason.'''
    fake_chrome = types.ModuleType("modules.open_chrome")
    fake_chrome.options = fake_chrome.driver = fake_chrome.actions = fake_chrome.wait = None
    sys.modules.setdefault("modules.open_chrome", fake_chrome)
    import runAiBot
    monkeypatch.setattr(runAiBot, "stop_reason", "")
    monkeypatch.setattr(runAiBot, "stopped_by_wall", False)
    return runAiBot


def test_first_stop_reason_wins(bot):
    bot.set_stop_reason("not logged in")
    bot.set_stop_reason("a later consequence")
    assert bot.stop_reason == "not logged in"


def test_no_job_cards_for_three_searches_stops_with_a_reason(bot, monkeypatch):
    visited = []
    monkeypatch.setattr(bot, "driver", types.SimpleNamespace(get=visited.append), raising=False)
    monkeypatch.setattr(bot, "get_applied_job_ids", lambda: set())
    monkeypatch.setattr(bot, "apply_filters", lambda: None)
    monkeypatch.setattr(bot.safety, "block_detected", lambda driver: False)
    monkeypatch.setattr(bot.safety, "layout_ok", lambda *a, **k: False)
    monkeypatch.setattr(bot, "randomize_search_order", False)

    bot.apply_to_jobs(["a", "b", "c", "d"])

    assert len(visited) == 3                     # stopped after the third miss, didn't try "d"
    assert "No job cards found" in bot.stop_reason


def test_security_check_stops_with_a_reason(bot, monkeypatch):
    monkeypatch.setattr(bot, "driver", types.SimpleNamespace(get=lambda url: None), raising=False)
    monkeypatch.setattr(bot, "get_applied_job_ids", lambda: set())
    monkeypatch.setattr(bot, "apply_filters", lambda: None)
    monkeypatch.setattr(bot.safety, "block_detected", lambda driver: True)

    bot.apply_to_jobs(["a"])

    assert bot.stopped_by_wall and "security check" in bot.stop_reason


def test_default_config_applies_to_easy_apply_and_external_jobs():
    import config.search
    assert config.search.easy_apply_only is False
