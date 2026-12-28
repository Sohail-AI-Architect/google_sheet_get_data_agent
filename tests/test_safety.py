from unittest.mock import patch
import pytest
from fetch_user_data.user_data import fetch_user_data_function
from whatsapp import send_whatsapp_message_function


def test_local(tmp_path, monkeypatch):
    path = tmp_path / "fixture.csv"
    path.write_text("ID,Name\n5,Demo\n5,Other\n")
    monkeypatch.setenv("PRIVATE_CSV_PATH", str(path))
    rows = fetch_user_data_function()
    assert len(rows) == 1 and rows[0]["name"] == "Demo"


def test_approval(monkeypatch):
    monkeypatch.setenv("APPROVED_RECIPIENT", "+12025550101")
    with patch("whatsapp.requests.post") as post:
        with pytest.raises(PermissionError):
            send_whatsapp_message_function("+12025550102", "demo", confirmed=True)
        with pytest.raises(PermissionError):
            send_whatsapp_message_function("+12025550101", "demo")
        post.assert_not_called()
