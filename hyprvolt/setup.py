"""First-run setup wizard.

Shown exactly once: while the instance has zero users, every request is steered
to /setup. The wizard creates the admin account and the initial instance
settings in one POST, signs the admin in, and hands over to the site setup
guide (core/guide.py), which walks the first site through. There is no seeded
account and no default password.
"""
import threading

from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from flask_login import login_user

from .auth import EMAIL_RE, MIN_PASSWORD
from .models import User, db, set_setting
from .permissions import public

bp = Blueprint("setup", __name__)

# Once a user exists the answer can never go back to True, so cache it for the
# life of the process and skip the query on every request.
_completed = {"done": False}
# Held while the admin is created, so only one request can finish the setup.
_creating = threading.Lock()


def needs_setup() -> bool:
    if _completed["done"]:
        return False
    if db.session.query(User.id).first() is not None:
        _completed["done"] = True
        return False
    return True


@bp.route("/setup")
@public
def wizard():
    if not needs_setup():
        return redirect(url_for("auth.login"))
    return render_template("setup.html")


@bp.route("/setup", methods=["POST"])
@public
def submit():
    if not needs_setup():
        return jsonify(error="This instance is already set up."), 409
    data = request.get_json(silent=True) or {}

    username = (data.get("username") or "").strip().lower()
    password = data.get("password") or ""
    if len(username) > 80 or not EMAIL_RE.match(username):
        return jsonify(error="Enter a valid email address."), 400
    if len(password) < MIN_PASSWORD:
        return jsonify(error=f"Passwords need at least {MIN_PASSWORD} characters."), 400

    try:
        worker = int(data.get("worker_minutes", 15))
    except (TypeError, ValueError):
        return jsonify(error="The background interval must be a number."), 400
    if not 0 <= worker <= 1440:
        return jsonify(error="The background interval must be between 0 and 1440 minutes."), 400

    admin = User(username=username, role="admin", can_see_secrets=True,
                 name=(data.get("name") or "").strip()[:120] or None,
                 theme=data.get("theme") if data.get("theme") in ("light", "dark", "system") else "dark")
    admin.set_password(password)
    # The check at the top is stale by now: other requests ran while this one
    # sent its body, which a client can delay for as long as it likes.
    with _creating:
        db.session.rollback()  # look again, not at what that check saw
        if not needs_setup():
            return jsonify(error="This instance is already set up."), 409
        db.session.add(admin)
        db.session.commit()
        _completed["done"] = True

    set_setting("registration_open", "1" if data.get("registration_open") else "0")
    set_setting("worker_minutes", str(worker))

    login_user(admin, remember=True)
    return jsonify(ok=True)
