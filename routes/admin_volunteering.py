# Evan Stone and David Adams
from flask import Blueprint, render_template, request, redirect, url_for, flash

from database.database import get_db
from utils.decorators import admin_required

admin_volunteering = Blueprint(
    "admin_volunteering",
    __name__,
    url_prefix="/admin/volunteering"
)


@admin_volunteering.route("/opportunities")
@admin_required
def opportunities():
    conn = get_db()

    try:
        opportunities = conn.execute(
            """
            SELECT
                VolunteerOpportunities.*,
                COUNT(VolunteerShifts.shift_id) AS shift_count
            FROM VolunteerOpportunities
            LEFT JOIN VolunteerShifts
                ON VolunteerOpportunities.opportunity_id =
                   VolunteerShifts.opportunity_id
            GROUP BY VolunteerOpportunities.opportunity_id
            ORDER BY VolunteerOpportunities.title
            """
        ).fetchall()

    finally:
        conn.close()

    return render_template(
        "admin/volunteer_opportunities.html",
        opportunities=opportunities
    )


@admin_volunteering.route("/opportunities/create", methods=["GET", "POST"])
@admin_required
def create_opportunity():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        if not title or not description:
            flash("Title and description are required.")
            return render_template("admin/create_opportunity.html")

        conn = get_db()

        try:
            conn.execute(
                """
                INSERT INTO VolunteerOpportunities (title, description)
                VALUES (?, ?)
                """,
                (title, description)
            )

            conn.commit()

            flash("Volunteer opportunity created successfully.")
            return redirect(url_for("admin_volunteering.opportunities"))

        finally:
            conn.close()

    return render_template("admin/create_opportunity.html")

@admin_volunteering.route("/opportunities/<int:opportunity_id>/edit", methods=["GET", "POST"])
@admin_required
def edit_opportunity(opportunity_id):
    conn = get_db()

    opportunity = conn.execute(
        """
        SELECT *
        FROM VolunteerOpportunities
        WHERE opportunity_id = ?
        """,
        (opportunity_id,)
    ).fetchone()

    if opportunity is None:
        conn.close()
        flash("Volunteer opportunity not found.")
        return redirect(url_for("admin_volunteering.opportunities"))

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        if not title or not description:
            flash("Title and description are required.")
        else:
            conn.execute(
                """
                UPDATE VolunteerOpportunities
                SET title = ?, description = ?
                WHERE opportunity_id = ?
                """,
                (title, description, opportunity_id)
            )
            conn.commit()
            conn.close()

            flash("Volunteer opportunity updated.")
            return redirect(url_for("admin_volunteering.opportunities"))

    conn.close()
    return render_template(
        "admin/edit_opportunity.html",
        opportunity=opportunity
    )



@admin_volunteering.route(
    "/opportunities/<int:opportunity_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_opportunity(opportunity_id):
    conn = get_db()

    try:
        # Check whether the opportunity exists
        opportunity = conn.execute(
            """
            SELECT opportunity_id
            FROM VolunteerOpportunities
            WHERE opportunity_id = ?
            """,
            (opportunity_id,)
        ).fetchone()

        if opportunity is None:
            flash("Volunteer opportunity not found.")
            return redirect(url_for("admin_volunteering.opportunities"))

        # Check whether any shifts have volunteer applications
        application_count = conn.execute(
            """
            SELECT COUNT(*)
            FROM VolunteerApplications
            WHERE shift_id IN (
                SELECT shift_id
                FROM VolunteerShifts
                WHERE opportunity_id = ?
            )
            """,
            (opportunity_id,)
        ).fetchone()[0]

        if application_count > 0:
            flash(
                "Cannot delete this opportunity because its shifts "
                "have volunteer applications. Remove the applications first."
            )
            return redirect(url_for("admin_volunteering.opportunities"))

        # Delete associated shifts
        conn.execute(
            """
            DELETE FROM VolunteerShifts
            WHERE opportunity_id = ?
            """,
            (opportunity_id,)
        )

        # Delete the opportunity
        conn.execute(
            """
            DELETE FROM VolunteerOpportunities
            WHERE opportunity_id = ?
            """,
            (opportunity_id,)
        )

        conn.commit()

        flash("Volunteer opportunity and its shifts deleted successfully.")

    except Exception as e:
        conn.rollback()
        flash(f"Error deleting volunteer opportunity: {str(e)}")

    finally:
        conn.close()

    return redirect(url_for("admin_volunteering.opportunities"))


@admin_volunteering.route("/opportunities/<int:opportunity_id>/shifts")
@admin_required
def shifts(opportunity_id):
    conn = get_db()

    opportunity = conn.execute(
        """
        SELECT *
        FROM VolunteerOpportunities
        WHERE opportunity_id = ?
        """,
        (opportunity_id,)
    ).fetchone()

    if opportunity is None:
        conn.close()
        flash("Volunteer opportunity not found.")
        return redirect(url_for("admin_volunteering.opportunities"))

    shifts = conn.execute(
        """
        SELECT *
        FROM VolunteerShifts
        WHERE opportunity_id = ?
        ORDER BY shift_date, time_start
        """,
        (opportunity_id,)
    ).fetchall()

    conn.close()

    return render_template(
        "admin/volunteer_shifts.html",
        opportunity=opportunity,
        shifts=shifts
    )


@admin_volunteering.route(
    "/opportunities/<int:opportunity_id>/shifts/create",
    methods=["GET", "POST"]
)
@admin_required
def create_shift(opportunity_id):
    conn = get_db()

    opportunity = conn.execute(
        """
        SELECT *
        FROM VolunteerOpportunities
        WHERE opportunity_id = ?
        """,
        (opportunity_id,)
    ).fetchone()

    if opportunity is None:
        conn.close()
        flash("Volunteer opportunity not found.")
        return redirect(url_for("admin_volunteering.opportunities"))

    if request.method == "POST":
        shift_date = request.form.get("shift_date", "").strip()
        time_start = request.form.get("time_start", "").strip()
        time_end = request.form.get("time_end", "").strip()
        capacity = request.form.get("capacity", "").strip()

        if not shift_date or not time_start or not time_end or not capacity:
            flash("Please fill out all fields.")
        else:
            try:
                capacity = int(capacity)

                if capacity < 1:
                    raise ValueError

                if time_end <= time_start:
                    flash("The end time must be later than the start time.")
                else:
                    conn.execute(
                        """
                        INSERT INTO VolunteerShifts (
                            opportunity_id,
                            shift_date,
                            time_start,
                            time_end,
                            capacity
                        )
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            opportunity_id,
                            shift_date,
                            time_start,
                            time_end,
                            capacity
                        )
                    )

                    conn.commit()
                    conn.close()

                    flash("Volunteer shift created.")
                    return redirect(url_for(
                        "admin_volunteering.shifts",
                        opportunity_id=opportunity_id
                    ))

            except ValueError:
                flash("Capacity must be a positive whole number.")

    conn.close()

    return render_template(
        "admin/create_shift.html",
        opportunity=opportunity
    )

@admin_volunteering.route(
    "/opportunities/<int:opportunity_id>/shifts/<int:shift_id>/edit",
    methods=["GET", "POST"]
)
@admin_required
def edit_shift(opportunity_id, shift_id):
    conn = get_db()

    opportunity = conn.execute(
        """
        SELECT *
        FROM VolunteerOpportunities
        WHERE opportunity_id = ?
        """,
        (opportunity_id,)
    ).fetchone()

    shift = conn.execute(
        """
        SELECT *
        FROM VolunteerShifts
        WHERE shift_id = ? AND opportunity_id = ?
        """,
        (shift_id, opportunity_id)
    ).fetchone()

    if opportunity is None or shift is None:
        conn.close()
        flash("Opportunity or shift not found.")
        return redirect(url_for("admin_volunteering.opportunities"))

    if request.method == "POST":
        shift_date = request.form.get("shift_date", "").strip()
        time_start = request.form.get("time_start", "").strip()
        time_end = request.form.get("time_end", "").strip()
        capacity = request.form.get("capacity", "").strip()

        if not shift_date or not time_start or not time_end or not capacity:
            flash("Please fill out all fields.")
        else:
            try:
                capacity = int(capacity)

                if capacity < 1:
                    raise ValueError

                if time_end <= time_start:
                    flash("The end time must be later than the start time.")
                else:
                    conn.execute(
                        """
                        UPDATE VolunteerShifts
                        SET shift_date = ?,
                            time_start = ?,
                            time_end = ?,
                            capacity = ?
                        WHERE shift_id = ?
                        """,
                        (
                            shift_date,
                            time_start,
                            time_end,
                            capacity,
                            shift_id
                        )
                    )

                    conn.commit()
                    conn.close()

                    flash("Volunteer shift updated.")
                    return redirect(url_for(
                        "admin_volunteering.shifts",
                        opportunity_id=opportunity_id
                    ))

            except ValueError:
                flash("Capacity must be a positive whole number.")

    conn.close()

    return render_template(
        "admin/edit_shift.html",
        opportunity=opportunity,
        shift=shift
    )



@admin_volunteering.route(
    "/opportunities/<int:opportunity_id>/shifts/<int:shift_id>/delete",
    methods=["POST"]
)
@admin_required
def delete_shift(opportunity_id, shift_id):
    conn = get_db()

    try:
        # Check that the shift exists and belongs to this opportunity
        shift = conn.execute(
            """
            SELECT shift_id
            FROM VolunteerShifts
            WHERE shift_id = ? AND opportunity_id = ?
            """,
            (shift_id, opportunity_id)
        ).fetchone()

        if shift is None:
            flash("Shift not found.")
            return redirect(url_for(
                "admin_volunteering.shifts",
                opportunity_id=opportunity_id
            ))

        # Delete all volunteer applications associated with this shift
        conn.execute(
            """
            DELETE FROM VolunteerApplications
            WHERE shift_id = ?
            """,
            (shift_id,)
        )

        # Delete the shift
        conn.execute(
            """
            DELETE FROM VolunteerShifts
            WHERE shift_id = ? AND opportunity_id = ?
            """,
            (shift_id, opportunity_id)
        )

        # Save both deletions
        conn.commit()

        flash(
            "Volunteer shift and its associated applications "
            "deleted successfully."
        )

    except Exception as e:
        conn.rollback()
        flash(f"Error deleting volunteer shift: {str(e)}")

    finally:
        conn.close()

    return redirect(url_for(
        "admin_volunteering.shifts",
        opportunity_id=opportunity_id
    ))
