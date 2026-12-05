
from flask import Blueprint, request, jsonify
from flask_login import login_user, logout_user, current_user
from models import User
from extensions import db
from sqlalchemy import select
from extensions import db, csrf

auth = Blueprint("auth", __name__, url_prefix="/api/auth")
csrf.exempt(auth)

@auth.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not name or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    if len(password) < 8:
        return jsonify({"error": "Password must be at least 8 characters"}), 400

    existing_user = db.session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    if existing_user:
        return jsonify({"error": "Email already registered"}), 409

    user = User(name=name, email=email)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    login_user(user)

    return jsonify({
        "message": "Registration successful",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }), 201


@auth.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = db.session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    if not user or not user.check_password(password):
        return jsonify({"error": "Invalid email or password"}), 401

    login_user(user)

    return jsonify({
        "message": "Login successful",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }), 200


@auth.route("/logout", methods=["POST"])
def logout():
    if current_user.is_authenticated:
        logout_user()

    return jsonify({"message": "Logged out successfully"}), 200

# =========================
# USER PROFILE
# =========================

@auth.route("/profile", methods=["GET"])
def get_profile():
    if not current_user.is_authenticated:
        return jsonify({"error": "Login required"}), 401

    return jsonify({
        "user": {
            "id": current_user.id,
            "name": current_user.name,
            "email": current_user.email
        }
    }), 200


@auth.route("/profile", methods=["PUT"])
def update_profile():
    if not current_user.is_authenticated:
        return jsonify({"error": "Login required"}), 401

    data = request.get_json(silent=True) or {}
    name = data.get("name")

    if not isinstance(name, str):
        return jsonify({"error": "Name is required"}), 400

    name = name.strip()

    if not name:
        return jsonify({"error": "Name cannot be empty"}), 400

    if len(name) > 100:
        return jsonify({"error": "Name cannot exceed 100 characters"}), 400

    current_user.name = name
    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully",
        "user": {
            "id": current_user.id,
            "name": current_user.name,
            "email": current_user.email
        }
    }), 200


# =========================
# CHANGE PASSWORD
# =========================

@auth.route("/change-password", methods=["POST"])
def change_password():
    if not current_user.is_authenticated:
        return jsonify({"error": "Login required"}), 401

    data = request.get_json(silent=True) or {}

    current_password = data.get("current_password", "")
    new_password = data.get("new_password", "")
    confirm_password = data.get("confirm_password", "")

    if not current_password or not new_password or not confirm_password:
        return jsonify({"error": "All password fields are required"}), 400

    if not current_user.check_password(current_password):
        return jsonify({"error": "Current password is incorrect"}), 401

    if len(new_password) < 8:
        return jsonify({"error": "New password must be at least 8 characters"}), 400

    if new_password != confirm_password:
        return jsonify({"error": "New passwords do not match"}), 400

    if current_password == new_password:
        return jsonify({"error": "New password must be different"}), 400

    current_user.set_password(new_password)
    db.session.commit()

    return jsonify({
        "message": "Password changed successfully"
    }), 200