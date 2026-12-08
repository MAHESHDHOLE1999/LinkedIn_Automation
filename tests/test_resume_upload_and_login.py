'''
Resume upload endpoint (app.py /api/resume) and the non-interactive manual-login wait
(modules/helpers.manual_login_retry), which used to loop forever when launched from the
control panel because the suppressed "Login Required" dialog never returned a value.
'''

import io
import json

import pytest


@pytest.fixture
def isolated(tmp_path, monkeypatch):
    import app
    import config._overrides as overrides
    cfg_path = str(tmp_path / "user_config.json")
    monkeypatch.setattr(app, "USER_CONFIG_PATH", cfg_path)
    monkeypatch.setattr(overrides, "USER_CONFIG_PATH", cfg_path)
    monkeypatch.setattr(app, "RESUME_DIR", str(tmp_path / "all resumes" / "uploaded"))
    monkeypatch.setattr(app, "ROOT", str(tmp_path))
    return tmp_path, cfg_path


def _post(client, name, data):
    return client.post("/api/resume", data={"resume": (io.BytesIO(data), name)},
                       content_type="multipart/form-data")


def test_valid_pdf_is_stored_and_becomes_default(client, isolated):
    tmp_path, cfg_path = isolated
    resp = _post(client, "My CV.pdf", b"%PDF-1.7 fake resume")
    body = resp.get_json()
    assert resp.status_code == 200 and body["ok"] and body["exists"]
    assert body["path"] == "all resumes/uploaded/My_CV.pdf"
    assert (tmp_path / "all resumes" / "uploaded" / "My_CV.pdf").read_bytes().startswith(b"%PDF-")
    with open(cfg_path, encoding="utf-8") as f:
        assert json.load(f)["questions"]["default_resume_path"] == body["path"]
    assert client.get("/api/resume").get_json()["name"] == "My_CV.pdf"


def test_replacing_the_resume_removes_the_old_file(client, isolated):
    tmp_path, _ = isolated
    _post(client, "old.pdf", b"%PDF-1.4 a")
    _post(client, "new.docx", b"PK\x03\x04 docx")
    assert sorted(p.name for p in (tmp_path / "all resumes" / "uploaded").iterdir()) == ["new.docx"]


@pytest.mark.parametrize("name, data, fragment", [
    ("resume.exe", b"MZ...", "Unsupported file type"),
    ("resume", b"%PDF-", "Unsupported file type"),
    ("resume.pdf", b"", "empty"),
    ("resume.pdf", b"<html>not a pdf", "doesn't look like a real PDF"),
    ("resume.pdf", b"%PDF-" + b"0" * (2 * 1024 * 1024), "too big"),
], ids=["exe", "no-extension", "empty", "fake-pdf", "over-2mb"])
def test_bad_uploads_get_a_clear_message(client, isolated, name, data, fragment):
    resp = _post(client, name, data)
    body = resp.get_json()
    assert resp.status_code in (400, 413)
    assert body["ok"] is False and fragment in body["error"]


def test_missing_file_field_is_explained(client, isolated):
    resp = client.post("/api/resume", data={}, content_type="multipart/form-data")
    assert resp.status_code == 400
    assert "choose a resume" in resp.get_json()["error"]


def test_resume_field_is_an_upload_in_the_schema(client):
    fields = [f for s in client.get("/api/schema").get_json() for f in s["fields"]]
    assert next(f for f in fields if f["key"] == "default_resume_path")["type"] == "resume"


def test_non_interactive_login_wait_returns_once_logged_in(monkeypatch):
    from modules import helpers
    monkeypatch.setattr(helpers, "sleep", lambda s: None)
    answers = iter([False, False, False, True])
    helpers.manual_login_retry(lambda: next(answers), interactive=False, timeout=60, poll_every=0)


def test_non_interactive_login_wait_times_out_with_clear_error(monkeypatch):
    from modules import helpers
    monkeypatch.setattr(helpers, "sleep", lambda s: None)
    with pytest.raises(helpers.LoginRequiredError, match="Not logged in to LinkedIn"):
        helpers.manual_login_retry(lambda: False, interactive=False, timeout=0, poll_every=0)
