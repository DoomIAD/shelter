# Evan Stone and David Adams

from flask import Blueprint, render_template, flash, redirect, url_for, request
from database.database import get_db
from utils.decorators import admin_required

admin_messages = Blueprint(
    "admin_messages",
    __name__,
    url_prefix="/admin/messages"
)


@admin_messages.route("/")
@admin_required
def index():
    conn = get_db()

    try:
        messages = conn.execute(
            """
            SELECT *
            FROM ContactMessages
            ORDER BY submitted_at DESC
            """
        ).fetchall()

        messages = [dict(message) for message in messages]

    finally:
        conn.close()

    return render_template(
        "admin/messages.html",
        messages=messages
    )



@admin_messages.route("/<int:message_id>", methods=["GET", "POST"])
@admin_required
def detail(message_id):
    conn = get_db()

    try:
        message = conn.execute(
            """
            SELECT *
            FROM ContactMessages
            WHERE message_id = ?
            """,
            (message_id,)
        ).fetchone()

        if message is None:
            flash("Contact message not found.")
            return redirect(url_for("admin_messages.index"))

        if request.method == "POST":
            action = request.form.get("action")

            if action == "update_status":
                status = request.form.get("status")

                if status not in ["new", "read", "resolved"]:
                    flash("Invalid message status.")
                else:
                    conn.execute(
                        """
                        UPDATE ContactMessages
                        SET status = ?
                        WHERE message_id = ?
                        """,
                        (status, message_id)
                    )
                    conn.commit()

                    flash("Message status updated.")
                    return redirect(
                        url_for("admin_messages.detail", message_id=message_id)
                    )

            elif action == "delete":
                conn.execute(
                    "DELETE FROM ContactMessages WHERE message_id = ?",
                    (message_id,)
                )
                conn.commit()

                flash("Message deleted.")
                return redirect(url_for("admin_messages.index"))

        # Retrieve the message again in case its status was changed
        message = conn.execute(
            """
            SELECT *
            FROM ContactMessages
            WHERE message_id = ?
            """,
            (message_id,)
        ).fetchone()

        message = dict(message)

    finally:
        conn.close()

    return render_template(
        "admin/message_detail.html",
        message=message
    )
