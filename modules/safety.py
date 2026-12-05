'''
License:    MIT License
            https://opensource.org/license/mit

Safeguards that keep an unattended run from doing more than you intended:

  * a daily application counter that survives restarts (so starting the tool five
    times in a day cannot bypass the per-run cap),
  * detection of LinkedIn "security check" / CAPTCHA / sign-in walls, on which the
    bot must stop and hand control back to you rather than push on,
  * a layout check that notices when the job-search page no longer looks the way the
    bot expects (LinkedIn changed something) before it fills in any application.

Nothing here tries to hide the automation from LinkedIn.
'''

import json
import os
import time
from datetime import date

STATE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".apply_state.json")

# URL fragments LinkedIn uses for verification walls and forced re-login.
BLOCK_URL_PARTS = ("/checkpoint/", "/challenge", "captcha", "/uas/login", "/authwall")
# Visible phrases on a security check page (lower-case, matched case-insensitively).
BLOCK_TEXTS = ("quick security check", "let’s do a quick security check", "let's do a quick security check",
               "verify you're a human", "verify you are a human", "we've restricted your account",
               "your account has been restricted")


def _today() -> str:
    return date.today().isoformat()


def applications_today(path: str = None) -> int:
    '''How many applications were counted today. Missing/corrupt file counts as zero.'''
    try:
        with open(path or STATE_PATH, "r", encoding="utf-8") as file:
            state = json.load(file)
        return int(state["count"]) if state.get("date") == _today() else 0
    except (OSError, ValueError, KeyError, TypeError):
        return 0


def record_application(path: str = None) -> int:
    '''Add one to today's count (resetting on a new day) and return the new total.'''
    total = applications_today(path) + 1
    try:
        with open(path or STATE_PATH, "w", encoding="utf-8") as file:
            json.dump({"date": _today(), "count": total}, file)
    except OSError:
        pass    # a read-only folder must not stop the run; the per-run cap still applies
    return total


def daily_cap_reached(cap: int, path: str = None) -> bool:
    '''True when `cap` (0 = unlimited) applications have already been made today.'''
    return bool(cap) and applications_today(path) >= cap


def looks_blocked(url: str, page_text: str = "") -> bool:
    '''Pure check: does this URL / page text look like a verification or sign-in wall?'''
    lowered_url = (url or "").lower()
    if any(part in lowered_url for part in BLOCK_URL_PARTS):
        return True
    lowered_text = (page_text or "").lower()
    return any(phrase in lowered_text for phrase in BLOCK_TEXTS)


def block_detected(driver) -> bool:
    '''Ask the live browser. Never raises: an unreadable page is not treated as a block.'''
    try:
        body = driver.find_element("tag name", "body").text
    except Exception:
        body = ""
    try:
        return looks_blocked(driver.current_url, body)
    except Exception:
        return False


def layout_ok(driver, job_card_xpath: str, filters_button_xpath: str, timeout: float = 8.0) -> bool:
    '''
    True if the job-search page has the things every run depends on: job cards or the
    "All filters" button. Polls up to `timeout` seconds because the page is still
    rendering right after a search. A page with neither is almost always a LinkedIn
    redesign (or a wall), not an empty search.
    '''
    deadline = time.monotonic() + timeout
    while True:
        try:
            if (driver.find_elements("xpath", job_card_xpath)
                    or driver.find_elements("xpath", filters_button_xpath)):
                return True
        except Exception:
            return False
        if time.monotonic() >= deadline:
            return False
        time.sleep(0.5)
