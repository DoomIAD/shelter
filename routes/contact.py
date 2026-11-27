# Evan Stone and David Adams

from flask import Blueprint, render_template, request, flash, redirect, url_for
from database.database import get_db

contact = Blueprint("contact", __name__)


@contact.route("/contact", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        if not all([name, email, subject, message]):
            flash("Please fill out all fields.")
            return render_template("contact.html")

        conn = get_db()

        try:
            conn.execute(
                """
                INSERT INTO ContactMessages (name, email, subject, message)
                VALUES (?, ?, ?, ?)
                """,
                (name, email, subject, message)
            )

            conn.commit()

        finally:
            conn.close()

        flash("Your message has been submitted successfully.")
        return redirect(url_for("contact.index"))

    return render_template("contact.html")
