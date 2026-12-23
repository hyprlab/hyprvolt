"""Another app at the same address: browsers share cookies between a host's
ports, so this one's sign-in needs cookies no other app sets."""
import pytest

from .conftest import token_for


def test_each_install_names_its_own_cookies(app):
    from hyprvolt.config import _cookie_name

    key = app.config["SECRET_KEY"]
    assert app.config["SESSION_COOKIE_NAME"] == _cookie_name("session", key)
    assert app.config["REMEMBER_COOKIE_NAME"] == _cookie_name("remember", key)
    assert _cookie_name("session", key) != _cookie_name("session", "another key")


def test_another_apps_cookies_sign_nobody_out(client, admin):
    client.set_cookie("session", "another-app")
    client.set_cookie("remember_token", "another-app")
    assert client.get("/api/entities", headers={"Accept": "application/json"}).status_code == 200
    assert client.get_cookie("session").value == "another-app"
    assert client.get_cookie("remember_token").value == "another-app"


@pytest.mark.parametrize("asked", [True, False])
def test_a_new_password_keeps_the_browser_as_remembered_as_it_was(app, admin, asked):
    here = app.test_client()
    token = token_for(here)
    here.post("/login", data={"_csrf": token, "username": "admin@example.com", "password": "password1",
                              **({"remember": "on"} if asked else {})})
    resp = here.post("/account/password", json={"current": "password1", "new": "password2"},
                     headers={"X-CSRF": token})
    assert resp.status_code == 200
    # Closing the browser drops the session cookie and leaves the remembered one.
    here.delete_cookie(app.config["SESSION_COOKIE_NAME"])
    assert here.get("/api/entities", headers={"Accept": "application/json"}).status_code == (200 if asked else 401)
