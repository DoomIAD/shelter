# Evan Stone and David Adams

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    jsonify
)
from database.database import get_db, init_db
from settings import SECRET_KEY
from werkzeug.security import generate_password_hash, check_password_hash
from routes.auth import auth
from utils.auth_helpers import get_current_user
from utils.decorators import admin_required

# Routes for blueprints
from routes.admin import admin
from routes.admin_animals import admin_animals
from routes.admin_applications import admin_applications
from routes.admin_users import admin_users
from routes.account import account
from routes.applications import applications
from routes.admin_volunteering import admin_volunteering
from routes.contact import contact
from routes.admin_messages import admin_messages

# DB getters/setters
from database.animals_access import *
from database.autofill_db import autofill_animals

# Initialize Flask application
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
app.secret_key = SECRET_KEY
app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(admin_animals)
app.register_blueprint(admin_applications)
app.register_blueprint(admin_users)
app.register_blueprint(account)
app.register_blueprint(applications)
app.register_blueprint(admin_volunteering)
app.register_blueprint(contact)
app.register_blueprint(admin_messages)

init_db()
#autofill_animals()

@app.context_processor
def inject_user():
    return {"current_user": get_current_user()}

# Home
@app.route("/")
def home():
    # Passes all of the animals saved to the DB
    animals = get_all_animals()
    user = get_current_user()
    favorites = []

    if user:
        favorites = get_favorites(user["user_id"])
    return render_template(
        "home.html",
        animals=animals,
        favorites=favorites,
        logged_in=user is not None
    )

# Animal Listing
@app.get('/animal_listing/<animal_id>')
def animal_listing(animal_id):

    animal = get_single_animal(animal_id)

    user = get_current_user()

    is_favorite = False

    if user and animal:
        favorites = get_favorites(user["user_id"])
        is_favorite = animal["animal_id"] in favorites

    return render_template(
        "animal_listing.html",
        animal=animal,
        is_favorite=is_favorite
    )

#===============================================================================
# Website Functions
@app.template_filter("age")
def age(months):
    if months >= 12:
        years = months // 12
        new_months = months % 12

        if years == 1:
            return f"{years} year"
        else:
            return f"{years} years"

    return f"{months} months"


# Toggle an animal in a user's favorites
@app.route("/toggle-favorite", methods=["POST"])
def toggle_favorite():

    # Get the currently authenticated user
    user = get_current_user()

    if not user:
        return jsonify({
            "success": False,
            "message": "You must be logged in to favorite animals."
        }), 401

    # Get the submitted animal ID
    data = request.get_json(silent=True)

    if not data or not data.get("animal_id"):
        return jsonify({
            "success": False,
            "message": "Animal ID is required."
        }), 400

    try:
        animal_id = int(data["animal_id"])
    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "Invalid animal ID."
        }), 400

    # Get the user's database ID
    user_id = user["user_id"]

    # Check whether the animal is already favorited
    favorites = get_favorites(user_id)

    if animal_id in favorites:

        success = remove_favorite(animal_id, user_id)
        action = "removed"

    else:

        success = add_favorite(animal_id, user_id)
        action = "added"

    if not success:
        return jsonify({
            "success": False,
            "message": "Unable to update favorites."
        }), 400

    return jsonify({
        "success": True,
        "action": action,
        "animal_id": animal_id
    })

# Run the Flask app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)