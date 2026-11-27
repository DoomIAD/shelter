# Evan Stone and David Adams
from flask import Blueprint, render_template, request, redirect, url_for, flash

from database.database import get_db
from utils.decorators import admin_required
from utils.auth_helpers import get_current_user

admin_users = Blueprint(
    "admin_users",
    __name__,
    url_prefix="/admin/users"
)


@admin_users.route("/")
@admin_required
def index():
    conn = get_db()

    try:
        users = conn.execute(
            """
            SELECT
                Users.user_id,
                Users.first_name,
                Users.last_name,
                Users.email,
                Users.phone,
                Users.created_at,
                Roles.name AS role
            FROM Users
            JOIN Roles
                ON Users.role_id = Roles.role_id
            ORDER BY Users.last_name, Users.first_name
            """
        ).fetchall()

    finally:
        conn.close()

    return render_template(
        "admin/users.html",
        users=users
    )

@admin_users.route("/<int:user_id>/edit", methods=["GET", "POST"])
@admin_required
def edit(user_id):
    conn = get_db()

    try:
        user = conn.execute(
            """
            SELECT Users.*, Roles.name AS role
            FROM Users
            JOIN Roles ON Users.role_id = Roles.role_id
            WHERE Users.user_id = ?
            """,
            (user_id,)
        ).fetchone()

        if user is None:
            flash("User not found.")
            return redirect(url_for("admin_users.index"))

        if request.method == "POST":
            first_name = request.form.get("first_name", "").strip()
            last_name = request.form.get("last_name", "").strip()
            email = request.form.get("email", "").strip().lower()
            phone = request.form.get("phone", "").strip()
            role = request.form.get("role", "").strip()

            if not first_name or not last_name or not email:
                flash("First name, last name, and email are required.")

            elif role not in ("admin", "user"):
                flash("Invalid account role.")

            else:
                existing_email = conn.execute(
                    """
                    SELECT user_id FROM Users
                    WHERE email = ? AND user_id != ?
                    """,
                    (email, user_id)
                ).fetchone()

                if existing_email:
                    flash("That email address is already in use.")

                else:
                    current_user = get_current_user()

                    if current_user["user_id"] == user_id and role != "admin":
                        flash("You cannot remove your own administrator privileges.")

                    else:
                        role_id = conn.execute(
                            "SELECT role_id FROM Roles WHERE name = ?",
                            (role,)
                        ).fetchone()["role_id"]

                        conn.execute(
                            """
                            UPDATE Users
                            SET first_name = ?,
                                last_name = ?,
                                email = ?,
                                phone = ?,
                                role_id = ?
                            WHERE user_id = ?
                            """,
                            (first_name, last_name, email, phone, role_id, user_id)
                        )

                        conn.commit()
                        flash("User updated successfully.")
                        return redirect(url_for("admin_users.index"))

        return render_template("admin/edit_user.html", user=user)

    finally:
        conn.close()


@admin_users.route("/<int:user_id>/delete", methods=["POST"])
@admin_required
def delete(user_id):
    current_user = get_current_user()

    # Prevent administrators from deleting their own account.
    if current_user["user_id"] == user_id:
        flash("You cannot delete your own account.")
        return redirect(url_for("admin_users.index"))

    conn = get_db()

    try:
        user = conn.execute(
            """
            SELECT Users.user_id, Roles.name AS role
            FROM Users
            JOIN Roles ON Users.role_id = Roles.role_id
            WHERE Users.user_id = ?
            """,
            (user_id,)
        ).fetchone()

        if user is None:
            flash("User not found.")
            return redirect(url_for("admin_users.index"))

        # Prevent deletion of the last administrator.
        if user["role"] == "admin":
            admin_count = conn.execute(
                """
                SELECT COUNT(*) AS total
                FROM Users
                JOIN Roles ON Users.role_id = Roles.role_id
                WHERE Roles.name = 'admin'
                """
            ).fetchone()["total"]

            if admin_count <= 1:
                flash("You cannot delete the last administrator.")
                return redirect(url_for("admin_users.index"))

        # Check whether this user has submitted applications.
        applications = conn.execute(
            """
            SELECT
                EXISTS(
                    SELECT 1 FROM AdoptionApplications
                    WHERE user_id = ?
                )
                OR
                EXISTS(
                    SELECT 1 FROM VolunteerApplications
                    WHERE user_id = ?
                ) AS has_applications
            """,
            (user_id, user_id)
        ).fetchone()["has_applications"]

        if applications:
            flash("This account cannot be deleted because it has submitted applications.")
            return redirect(url_for("admin_users.edit", user_id=user_id))

        # Preserve application history if this user reviewed applications.
        reviewed_applications = conn.execute(
            """
            SELECT
                EXISTS(
                    SELECT 1 FROM AdoptionApplications
                    WHERE reviewed_by = ?
                )
                OR
                EXISTS(
                    SELECT 1 FROM VolunteerApplications
                    WHERE reviewed_by = ?
                ) AS has_reviews
            """,
            (user_id, user_id)
        ).fetchone()["has_reviews"]

        if reviewed_applications:
            flash("This account cannot be deleted because it has reviewed applications.")
            return redirect(url_for("admin_users.edit", user_id=user_id))

        # Remove records that depend on this user.
        conn.execute("DELETE FROM Favorites WHERE user_id = ?", (user_id,))
        conn.execute("DELETE FROM Sessions WHERE user_id = ?", (user_id,))

        # Finally, delete the user.
        conn.execute(
            "DELETE FROM Users WHERE user_id = ?",
            (user_id,)
        )

        conn.commit()
        flash("User deleted successfully.")

        return redirect(url_for("admin_users.index"))

    except Exception as e:
        conn.rollback()
        print(f"Error deleting user: {e}")
        flash(f"An error occurred while deleting this account: {e}")

        return redirect(url_for("admin_users.index"))

    finally:
        conn.close()