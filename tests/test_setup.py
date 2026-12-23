"""The first-run wizard makes one admin, however the requests are timed."""
import io
import json
import threading

from hyprvolt.models import User

from .conftest import token_for

GOOD = {"username": "admin@example.com", "password": "password1"}


def submit(client, csrf, **fields):
    return client.post("/setup", json={**GOOD, **fields}, headers={"X-CSRF": csrf})


class HeldBody(io.BytesIO):
    """A request body that arrives only after something else has happened."""

    def __init__(self, data, first):
        super().__init__(data)
        self.first = first

    def _wait(self):
        if self.first:
            first, self.first = self.first, None
            thread = threading.Thread(target=first)
            thread.start()
            thread.join()

    def read(self, *args):
        self._wait()
        return super().read(*args)

    def readinto(self, buffer):
        self._wait()
        return super().readinto(buffer)


def test_a_request_held_open_during_setup_gets_no_account(app, client, csrf):
    """Its headers came before the owner finished the wizard, its body after."""
    late = app.test_client()
    token, codes = token_for(late), []
    data = json.dumps({**GOOD, "username": "late@example.com"}).encode()
    body = HeldBody(data, lambda: codes.append(submit(client, csrf).status_code))
    held = late.post(
        "/setup",
        input_stream=body,
        content_length=len(data),
        content_type="application/json",
        headers={"X-CSRF": token},
    )
    assert codes == [200] and held.status_code == 409
    with app.app_context():
        assert [u.username for u in User.query] == ["admin@example.com"]


def test_requests_at_once_make_one_admin(app):
    visitors = [app.test_client() for _ in range(6)]
    ready = [(n, visitor, token_for(visitor)) for n, visitor in enumerate(visitors)]
    together, codes = threading.Barrier(len(ready)), []

    def go(n, visitor, token):
        together.wait()
        codes.append(submit(visitor, token, username=f"user{n}@example.com").status_code)

    threads = [threading.Thread(target=go, args=each) for each in ready]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sorted(codes) == [200, 409, 409, 409, 409, 409]
    with app.app_context():
        assert User.query.count() == 1
