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


"""
CREATE TABLE IF NOT EXISTS Favorites (
                user_id INTEGER NOT NULL,
                animal_id INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, animal_id),
                FOREIGN KEY (user_id) REFERENCES Users(user_id),
                FOREIGN KEY (animal_id) REFERENCES Animals(animal_id)
            );

CREATE TABLE IF NOT EXISTS Users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                role_id INTEGER NOT NULL,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                phone TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (role_id) REFERENCES Roles(role_id)
            );
"""

# Adds an animal to user's favorites
def add_favorite(animal_id, user_id):
    db = get_db()
    db.execute("""
        INSERT INTO Favorites (user_id, animal_id)
        VALUES (?, ?)
    """, (user_id, animal_id))

    db.commit()
    return True

# Removes an animal from a user's favorites
def remove_favorite(animal_id, user_id):
    db = get_db()

    cursor = db.execute("""
        DELETE FROM Favorites
        WHERE animal_id = ? AND user_id = ?
    """, (animal_id, user_id))

    db.commit()

    return cursor.rowcount > 0

# Gets a list of animal_id that are in the user's favorites
def get_favorites(user_id):
    db = get_db()

    favorites = db.execute("""
        SELECT animal_id
        FROM Favorites
        WHERE user_id = ?
        ORDER BY created_at DESC
    """, (user_id,)).fetchall()

    return [row["animal_id"] for row in favorites]
