# Evan Stone and David Adams
from flask import Blueprint, render_template, request, redirect, url_for, flash

from database.database import get_db
from utils.decorators import admin_required
from utils.auth_helpers import get_current_user

admin_applications = Blueprint(
    "admin_applications",
    __name__,
    url_prefix="/admin"
)


@admin_applications.route("/adoptions")
@admin_required
def adoptions():
    conn = get_db()

    try:
        applications = conn.execute(
            """
            SELECT
                AdoptionApplications.*,
                Users.first_name,
                Users.last_name,
                Users.email,
                Animals.name AS animal_name
            FROM AdoptionApplications
            JOIN Users
                ON AdoptionApplications.user_id = Users.user_id
            JOIN Animals
                ON AdoptionApplications.animal_id = Animals.animal_id
            ORDER BY AdoptionApplications.submitted_at DESC
            """
        ).fetchall()

    finally:
        conn.close()

    return render_template(
        "admin/adoptions.html",
        applications=applications
    )

@admin_applications.route("/adoptions/<int:adopt_id>", methods=["GET", "POST"])
@admin_required
def adoption_detail(adopt_id):
    conn = get_db()

    try:
        application = conn.execute(
            """
            SELECT
                AdoptionApplications.*,
                Users.first_name,
                Users.last_name,
                Users.email,
                Animals.name AS animal_name
            FROM AdoptionApplications
            JOIN Users
                ON AdoptionApplications.user_id = Users.user_id
            JOIN Animals
                ON AdoptionApplications.animal_id = Animals.animal_id
            WHERE AdoptionApplications.adopt_id = ?
            """,
            (adopt_id,)
        ).fetchone()

        if application is None:
            flash("Adoption application not found.")
            return redirect(url_for("admin_applications.adoptions"))

        if request.method == "POST":
            status = request.form.get("status", "").strip()
            notes = request.form.get("notes", "").strip()

            if status not in ["pending", "approved", "rejected"]:
                flash("Invalid application status.")

            else:
                admin = get_current_user()

                conn.execute(
                    """
                    UPDATE AdoptionApplications
                    SET
                        status = ?,
                        notes = ?,
                        reviewed_by = ?,
                        reviewed_at = CURRENT_TIMESTAMP
                    WHERE adopt_id = ?
                    """,
                    (
                        status,
                        notes,
                        admin["user_id"],
                        adopt_id
                    )
                )

                conn.commit()

                flash("Adoption application updated.")
                return redirect(
                    url_for(
                        "admin_applications.adoption_detail",
                        adopt_id=adopt_id
                    )
                )

        # Retrieve updated information after a POST validation error
        application = conn.execute(
            """
            SELECT
                AdoptionApplications.*,
                Users.first_name,
                Users.last_name,
                Users.email,
                Animals.name AS animal_name
            FROM AdoptionApplications
            JOIN Users
                ON AdoptionApplications.user_id = Users.user_id
            JOIN Animals
                ON AdoptionApplications.animal_id = Animals.animal_id
            WHERE AdoptionApplications.adopt_id = ?
            """,
            (adopt_id,)
        ).fetchone()

    finally:
        conn.close()

    return render_template(
        "admin/adoption_detail.html",
        application=application
    )


@admin_applications.route("/volunteering")
@admin_required
def volunteering():
    conn = get_db()

    try:
        applications = conn.execute(
            """
            SELECT
                VolunteerApplications.*,
                Users.first_name,
                Users.last_name,
                Users.email,
                VolunteerOpportunities.title AS opportunity_title,
                VolunteerShifts.shift_date,
                VolunteerShifts.time_start,
                VolunteerShifts.time_end
            FROM VolunteerApplications
            JOIN Users
                ON VolunteerApplications.user_id = Users.user_id
            JOIN VolunteerShifts
                ON VolunteerApplications.shift_id = VolunteerShifts.shift_id
            JOIN VolunteerOpportunities
                ON VolunteerShifts.opportunity_id =
                   VolunteerOpportunities.opportunity_id
            ORDER BY VolunteerApplications.submitted_at DESC
            """
        ).fetchall()

    finally:
        conn.close()

    return render_template(
        "admin/volunteering.html",
        applications=applications
    )

@admin_applications.route("/volunteering/<int:volunteer_id>", methods=["GET", "POST"])
@admin_required
def volunteer_detail(volunteer_id):
    conn = get_db()

    try:
        application = conn.execute(
            """
            SELECT
                VolunteerApplications.*,
                Users.first_name,
                Users.last_name,
                Users.email,
                VolunteerOpportunities.title AS opportunity_title,
                VolunteerShifts.shift_date,
                VolunteerShifts.time_start,
                VolunteerShifts.time_end
            FROM VolunteerApplications
            JOIN Users
                ON VolunteerApplications.user_id = Users.user_id
            JOIN VolunteerShifts
                ON VolunteerApplications.shift_id = VolunteerShifts.shift_id
            JOIN VolunteerOpportunities
                ON VolunteerShifts.opportunity_id =
                   VolunteerOpportunities.opportunity_id
            WHERE VolunteerApplications.volunteer_id = ?
            """,
            (volunteer_id,)
        ).fetchone()

        if application is None:
            flash("Volunteer application not found.")
            return redirect(url_for("admin_applications.volunteering"))

        if request.method == "POST":
            status = request.form.get("status", "").strip()
            notes = request.form.get("notes", "").strip()

            if status not in ["pending", "approved", "rejected"]:
                flash("Invalid application status.")

            else:
                admin = get_current_user()

                conn.execute(
                    """
                    UPDATE VolunteerApplications
                    SET
                        status = ?,
                        notes = ?,
                        reviewed_by = ?,
                        reviewed_at = CURRENT_TIMESTAMP
                    WHERE volunteer_id = ?
                    """,
                    (
                        status,
                        notes,
                        admin["user_id"],
                        volunteer_id
                    )
                )

                conn.commit()

                flash("Volunteer application updated.")
                return redirect(
                    url_for(
                        "admin_applications.volunteer_detail",
                        volunteer_id=volunteer_id
                    )
                )

        # Retrieve the application again after validation errors
        application = conn.execute(
            """
            SELECT
                VolunteerApplications.*,
                Users.first_name,
                Users.last_name,
                Users.email,
                VolunteerOpportunities.title AS opportunity_title,
                VolunteerShifts.shift_date,
                VolunteerShifts.time_start,
                VolunteerShifts.time_end
            FROM VolunteerApplications
            JOIN Users
                ON VolunteerApplications.user_id = Users.user_id
            JOIN VolunteerShifts
                ON VolunteerApplications.shift_id = VolunteerShifts.shift_id
            JOIN VolunteerOpportunities
                ON VolunteerShifts.opportunity_id =
                   VolunteerOpportunities.opportunity_id
            WHERE VolunteerApplications.volunteer_id = ?
            """,
            (volunteer_id,)
        ).fetchone()

    finally:
        conn.close()

    return render_template(
        "admin/volunteer_detail.html",
        application=application
    )