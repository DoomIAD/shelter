# Evan Stone and David Adams
from database.database import get_db

# Returns all animals and their medical information
def get_all_animals():
    db = get_db()

    animals = db.execute("""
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
        ORDER BY Animals.name ASC
    """).fetchall()

    return [dict(animal) for animal in animals]


# Returns one animal and its medical information
def get_single_animal(animal_id):
    db = get_db()

    animal = db.execute("""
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
    """, (animal_id,)).fetchone()

    return dict(animal) if animal else None
