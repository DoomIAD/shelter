# Evan Stone and David Adams
from flask import Blueprint, render_template, redirect, url_for, flash, request

from database.database import get_db
from utils.auth_helpers import get_current_user
from werkzeug.security import check_password_hash, generate_password_hash

account = Blueprint("account", __name__)


@account.route("/account")
def index():
    current_user = get_current_user()

    if current_user is None:
        flash("Please log in to view your account.")
        return redirect(url_for("auth.login"))

    conn = get_db()

    try:
        user = conn.execute(
            """
            SELECT user_id, first_name, last_name, email,
                   phone, created_at
            FROM Users
            WHERE user_id = ?
            """,
            (current_user["user_id"],)
        ).fetchone()

    finally:
        conn.close()

    if user is None:
        flash("Account not found.")
        return redirect(url_for("auth.login"))

    return render_template("account.html", user=user)

@account.route("/account/update", methods=["POST"])
def update():
    current_user = get_current_user()

    if current_user is None:
        flash("Please log in to update your account.")
        return redirect(url_for("auth.login"))

    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    email = request.form.get("email", "").strip().lower()
    phone = request.form.get("phone", "").strip()

    if not first_name or not last_name or not email:
        flash("First name, last name, and email are required.")
        return redirect(url_for("account.index"))

    conn = get_db()

    try:
        existing_email = conn.execute(
            """
            SELECT user_id FROM Users
            WHERE email = ? AND user_id != ?
            """,
            (email, current_user["user_id"])
        ).fetchone()

        if existing_email:
            flash("That email address is already in use.")
            return redirect(url_for("account.index"))

        conn.execute(
            """
            UPDATE Users
            SET first_name = ?,
                last_name = ?,
                email = ?,
                phone = ?
            WHERE user_id = ?
            """,
            (first_name, last_name, email, phone, current_user["user_id"])
        )

        conn.commit()
        flash("Your account information has been updated.")

    finally:
        conn.close()

    return redirect(url_for("account.index"))

@account.route("/account/change-password", methods=["POST"])
def change_password():
    current_user = get_current_user()

    if current_user is None:
        flash("Please log in to change your password.")
        return redirect(url_for("auth.login"))

    current_password = request.form.get("current_password", "")
    new_password = request.form.get("new_password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not current_password or not new_password or not confirm_password:
        flash("All password fields are required.")
        return redirect(url_for("account.index"))

    if len(new_password) < 8:
        flash("Your new password must be at least 8 characters long.")
        return redirect(url_for("account.index"))

    if new_password != confirm_password:
        flash("Your new passwords do not match.")
        return redirect(url_for("account.index"))

    conn = get_db()

    try:
        user = conn.execute(
            """
            SELECT password_hash
            FROM Users
            WHERE user_id = ?
            """,
            (current_user["user_id"],)
        ).fetchone()

        if user is None or not check_password_hash(
            user["password_hash"], current_password
        ):
            flash("Your current password is incorrect.")
            return redirect(url_for("account.index"))

        password_hash = generate_password_hash(new_password)

        conn.execute(
            """
            UPDATE Users
            SET password_hash = ?
            WHERE user_id = ?
            """,
            (password_hash, current_user["user_id"])
        )

        conn.commit()
        flash("Your password has been changed successfully.")

    finally:
        conn.close()

    return redirect(url_for("account.index"))