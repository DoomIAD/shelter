# Evan Stone and David Adams
import os
import uuid

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    current_app
)

from werkzeug.utils import secure_filename
from database.database import get_db
from utils.decorators import admin_required

admin_animals = Blueprint(
    "admin_animals",
    __name__,
    url_prefix="/admin/animals"
)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

@admin_animals.route("/")
@admin_required
def index():
    conn = get_db()

    try:
        animals = conn.execute(
            """
            SELECT *
            FROM Animals
            ORDER BY name ASC
            """
        ).fetchall()

    finally:
        conn.close()

    return render_template(
        "admin/animals.html",
        animals=animals
    )

@admin_animals.route("/add", methods=["GET", "POST"])
@admin_required
def add():
    if request.method == "POST":
        animal_type = request.form.get("type", "").strip()
        name = request.form.get("name", "").strip()
        breed = request.form.get("breed", "").strip()
        age_months = request.form.get("age_months", "").strip()
        size = request.form.get("size", "").strip()
        sex = request.form.get("sex", "").strip()
        description = request.form.get("description", "").strip()
        vaccinations = request.form.get("vaccinations", "").strip()
        spayed_neutered = request.form.get("is_spayed_neutered")
        dietary_needs = request.form.get("dietary_needs", "").strip()
        behavior = request.form.get("behavior", "").strip()
        special_care = request.form.get("special_care", "").strip()

        if spayed_neutered == "unknown":
            spayed_neutered = None
        else:
            spayed_neutered = int(spayed_neutered) if spayed_neutered else None

        # Check required fields
        if not all([
            animal_type, name, breed, age_months,
            size, sex, description,
            vaccinations, dietary_needs, behavior,
            request.form.get("is_spayed_neutered")
        ]):
            flash("Please fill out all required fields.")
            return render_template("admin/add_animal.html")

        # Validate age
        try:
            age_months = int(age_months)
            if age_months < 0:
                raise ValueError
        except ValueError:
            flash("Age must be a valid number of months.")
            return render_template("admin/add_animal.html")

        image = request.files.get("image")

        # Validate image before inserting the animal
        if image and image.filename:
            if not allowed_file(image.filename):
                flash("Please upload a PNG, JPG, JPEG, GIF, or WEBP image.")
                return render_template("admin/add_animal.html")

        conn = get_db()
        saved_image_path = None

        try:
            # Insert animal first so SQLite generates its ID
            cursor = conn.execute(
                """
                INSERT INTO Animals (
                    type,
                    name,
                    breed,
                    age_months,
                    size,
                    sex,
                    description
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    animal_type,
                    name,
                    breed,
                    age_months,
                    size,
                    sex,
                    description
                )
            )

            animal_id = cursor.lastrowid

            conn.execute(
                """
                INSERT INTO MedicalRecords (
                    animal_id,
                    vaccinations,
                    is_spayed_neutered,
                    dietary_needs,
                    behavior,
                    special_care
                )
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    animal_id,
                    vaccinations,
                    spayed_neutered,
                    dietary_needs,
                    behavior,
                    special_care
                )
            )

            # Save image using the animal ID as its filename
            if image and image.filename:
                safe_filename = secure_filename(image.filename)
                extension = safe_filename.rsplit(".", 1)[1].lower()

                filename = f"{animal_id}.{extension}"

                upload_folder = os.path.join(
                    current_app.static_folder,
                    "images",
                    "animals"
                )

                os.makedirs(upload_folder, exist_ok=True)

                saved_image_path = os.path.join(upload_folder, filename)
                image.save(saved_image_path)

                # Update the animal with its image path
                conn.execute(
                    """
                    UPDATE Animals
                    SET image_path = ?
                    WHERE animal_id = ?
                    """,
                    (extension, animal_id)
                )

            conn.commit()

        except Exception:
            conn.rollback()

            if saved_image_path and os.path.exists(saved_image_path):
                os.remove(saved_image_path)

            raise

        finally:
            conn.close()

        flash(f"{name} was successfully added.")
        return redirect(url_for("admin_animals.index"))

    return render_template("admin/add_animal.html")



@admin_animals.route("/<int:animal_id>/edit", methods=["GET", "POST"])
@admin_required
def edit(animal_id):
    conn = get_db()

    try:
        if request.method == "POST":
            animal_type = request.form.get("type", "").strip()
            name = request.form.get("name", "").strip()
            breed = request.form.get("breed", "").strip()
            age_months = request.form.get("age_months", "").strip()
            size = request.form.get("size", "").strip()
            sex = request.form.get("sex", "").strip()
            description = request.form.get("description", "").strip()
            status = request.form.get("status", "").strip()

            # Medical information
            vaccinations = request.form.get("vaccinations", "").strip()
            spayed_neutered = request.form.get("is_spayed_neutered", "")
            dietary_needs = request.form.get("dietary_needs", "").strip()
            behavior = request.form.get("behavior", "").strip()
            special_care = request.form.get("special_care", "").strip()

            # Validate required fields
            if not all([
                animal_type, name, breed, age_months,
                size, sex, description, status,
                vaccinations, spayed_neutered,
                dietary_needs, behavior
            ]):
                flash("Please fill out all required fields.")

            else:
                # Validate age
                try:
                    age_months = int(age_months)

                    if age_months < 0:
                        raise ValueError

                except ValueError:
                    flash("Age must be a valid number of months.")

                else:
                    if status not in ["available", "pending", "adopted"]:
                        flash("Invalid animal status.")

                    elif spayed_neutered not in ["1", "0", "unknown"]:
                        flash("Invalid spayed/neutered selection.")

                    else:
                        if spayed_neutered == "unknown":
                            spayed_neutered = None
                        else:
                            spayed_neutered = int(spayed_neutered)

                        conn.execute(
                            """
                            UPDATE Animals
                            SET
                                type = ?,
                                name = ?,
                                breed = ?,
                                age_months = ?,
                                size = ?,
                                sex = ?,
                                description = ?,
                                status = ?
                            WHERE animal_id = ?
                            """,
                            (
                                animal_type, name, breed, age_months,
                                size, sex, description, status, animal_id
                            )
                        )

                        # Update or create the medical record
                        conn.execute(
                            """
                            INSERT INTO MedicalRecords (
                                animal_id, vaccinations, is_spayed_neutered,
                                dietary_needs, behavior, special_care
                            )
                            VALUES (?, ?, ?, ?, ?, ?)
                            ON CONFLICT(animal_id) DO UPDATE SET
                                vaccinations = excluded.vaccinations,
                                is_spayed_neutered = excluded.is_spayed_neutered,
                                dietary_needs = excluded.dietary_needs,
                                behavior = excluded.behavior,
                                special_care = excluded.special_care
                            """,
                            (
                                animal_id, vaccinations, spayed_neutered,
                                dietary_needs, behavior, special_care
                            )
                        )

                        conn.commit()

                        flash(f"{name} was successfully updated.")
                        return redirect(url_for("admin_animals.index"))

        # Retrieve animal and medical information for the form
        animal = conn.execute(
            """
            SELECT
                Animals.*,
                MedicalRecords.vaccinations,
                MedicalRecords.is_spayed_neutered,
                MedicalRecords.dietary_needs,
                MedicalRecords.behavior,
                MedicalRecords.special_care
            FROM Animals
            LEFT JOIN MedicalRecords
                ON Animals.animal_id = MedicalRecords.animal_id
            WHERE Animals.animal_id = ?
            """,
            (animal_id,)
        ).fetchone()

        if animal is None:
            flash("Animal not found.")
            return redirect(url_for("admin_animals.index"))

    finally:
        conn.close()

    return render_template(
        "admin/edit_animal.html",
        animal=animal
    )


@admin_animals.route("/delete/<int:animal_id>", methods=["POST"])
@admin_required
def delete(animal_id):
    conn = get_db()

    try:
        # Retrieve the animal
        animal = conn.execute(
            "SELECT * FROM Animals WHERE animal_id = ?",
            (animal_id,)
        ).fetchone()

        if animal is None:
            flash("Animal not found.")
            return redirect(url_for("admin_animals.index"))

        # Delete dependent records first
        conn.execute(
            "DELETE FROM MedicalRecords WHERE animal_id = ?",
            (animal_id,)
        )

        conn.execute(
            "DELETE FROM Favorites WHERE animal_id = ?",
            (animal_id,)
        )

        conn.execute(
            "DELETE FROM AdoptionApplications WHERE animal_id = ?",
            (animal_id,)
        )

        # Delete the animal
        conn.execute(
            "DELETE FROM Animals WHERE animal_id = ?",
            (animal_id,)
        )

        conn.commit()

        # Delete the associated image
        image_path = animal["image_path"]

        if image_path:
            full_image_path = os.path.join(
                current_app.static_folder,
                "images",
                "animals",
                image_path
            )

            if os.path.isfile(full_image_path):
                os.remove(full_image_path)

        flash(f"{animal['name']} was successfully deleted.")

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()

    return redirect(url_for("admin_animals.index"))
