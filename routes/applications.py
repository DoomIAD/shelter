# Evan Stone and David Adams
from flask import Blueprint, render_template, redirect, url_for, flash, request

from database.database import get_db
from utils.auth_helpers import get_current_user

applications = Blueprint("applications", __name__)


@applications.route("/adoption/<int:animal_id>", methods=["GET", "POST"])
def adoption(animal_id):
    current_user = get_current_user()

    if current_user is None:
        flash("Please log in to submit an adoption application.")
        return redirect(url_for("auth.login"))

    conn = get_db()

    try:
        animal = conn.execute(
            """
            SELECT *
            FROM Animals
            WHERE animal_id = ?
            """,
            (animal_id,)
        ).fetchone()

        if animal is None:
            flash("Animal not found.")
            return redirect(url_for("home"))

        if animal["status"] != "available":
            flash("This animal is not currently available for adoption.")
            return redirect(url_for("home"))

        if request.method == "POST":
            address_line = request.form.get("address_line", "").strip()
            city = request.form.get("city", "").strip()
            state = request.form.get("state", "").strip()
            zip_code = request.form.get("zip_code", "").strip()
            phone = request.form.get("phone", "").strip()
            living_situation = request.form.get("living_situation", "").strip()
            pet_experience = request.form.get("pet_experience", "").strip()
            additional_info = request.form.get("additional_info", "").strip()

            if not all([
                address_line, city, state, zip_code,
                phone, living_situation, pet_experience
            ]):
                flash("Please complete all required fields.")

            else:
                conn.execute(
                    """
                    INSERT INTO AdoptionApplications (
                        user_id, animal_id, address_line, city,
                        state, zip_code, phone, living_situation,
                        pet_experience, additional_info
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        current_user["user_id"],
                        animal_id,
                        address_line,
                        city,
                        state,
                        zip_code,
                        phone,
                        living_situation,
                        pet_experience,
                        additional_info
                    )
                )

                conn.commit()

                flash("Your adoption application has been submitted.")
                return redirect(url_for("home"))

        return render_template(
            "applications/adoption.html",
            animal=animal
        )

    finally:
        conn.close()

@applications.route("/volunteer")
def volunteer():
    conn = get_db()

    shifts = conn.execute(
        """
        SELECT
            VolunteerShifts.*,
            VolunteerOpportunities.title,
            VolunteerOpportunities.description,
            VolunteerShifts.capacity - (
                SELECT COUNT(*)
                FROM VolunteerApplications
                WHERE VolunteerApplications.shift_id = VolunteerShifts.shift_id
                AND VolunteerApplications.status IN ('pending', 'approved')
            ) AS spots_remaining
        FROM VolunteerShifts
        JOIN VolunteerOpportunities
            ON VolunteerShifts.opportunity_id = VolunteerOpportunities.opportunity_id
        WHERE VolunteerShifts.shift_date >= date('now')
        AND VolunteerShifts.capacity > (
            SELECT COUNT(*)
            FROM VolunteerApplications
            WHERE VolunteerApplications.shift_id = VolunteerShifts.shift_id
            AND VolunteerApplications.status IN ('pending', 'approved')
        )
        ORDER BY VolunteerShifts.shift_date, VolunteerShifts.time_start
        """
    ).fetchall()

    conn.close()

    return render_template(
        "applications/volunteer.html",
        shifts=shifts
    )

@applications.route("/volunteer/<int:shift_id>", methods=["GET", "POST"])
def volunteer_apply(shift_id):
    current_user = get_current_user()

    if current_user is None:
        flash("Please log in to apply for a volunteer shift.")
        return redirect(url_for("auth.login"))

    conn = get_db()

    shift = conn.execute(
        """
        SELECT
            VolunteerShifts.*,
            VolunteerOpportunities.title,
            VolunteerOpportunities.description,
            VolunteerShifts.capacity - (
                SELECT COUNT(*)
                FROM VolunteerApplications
                WHERE VolunteerApplications.shift_id = VolunteerShifts.shift_id
                AND VolunteerApplications.status IN ('pending', 'approved')
            ) AS spots_remaining
        FROM VolunteerShifts
        JOIN VolunteerOpportunities
            ON VolunteerShifts.opportunity_id = VolunteerOpportunities.opportunity_id
        WHERE VolunteerShifts.shift_id = ?
        """,
        (shift_id,)
    ).fetchone()

    if shift is None:
        conn.close()
        flash("Volunteer shift not found.")
        return redirect(url_for("applications.volunteer"))

    if request.method == "POST":
        application_info = request.form.get("application_info", "").strip()

        if not application_info:
            flash("Please provide some information about yourself.")
        elif shift["spots_remaining"] <= 0:
            conn.close()
            flash("This shift is already full.")
            return redirect(url_for("applications.volunteer"))
        else:
            conn.execute(
                """
                INSERT INTO VolunteerApplications (
                    user_id,
                    shift_id,
                    application_info
                )
                VALUES (?, ?, ?)
                """,
                (
                    current_user["user_id"],
                    shift_id,
                    application_info
                )
            )

            conn.commit()
            conn.close()

            flash("Your volunteer application has been submitted.")
            return redirect(url_for("applications.volunteer"))

    conn.close()

    return render_template(
        "applications/volunteer_apply.html",
        shift=shift
    )