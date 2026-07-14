"""
Authentication blueprint: register, login, logout, profile management.
"""
from flask import Blueprint, render_template, redirect, url_for, request, flash, current_app
from flask_login import login_user, logout_user, login_required, current_user

from app import db
from app.models import User
from app.utils import is_valid_username, is_valid_email, password_strength_errors

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        confirm_password = request.form.get("confirm_password") or ""

        errors = []

        if not is_valid_username(username):
            errors.append("Username must be 3-20 characters: letters, numbers, underscore only.")
        if not is_valid_email(email):
            errors.append("Please enter a valid email address.")
        errors.extend(password_strength_errors(password, current_app.config["MIN_PASSWORD_LENGTH"]))
        if password != confirm_password:
            errors.append("Passwords do not match.")

        if not errors:
            if User.query.filter_by(username=username).first():
                errors.append("This username is already taken.")
            if User.query.filter_by(email=email).first():
                errors.append("An account with this email already exists.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template("register.html", username=username, email=email)

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        login_user(user)
        flash(f"Welcome to CMD Master, {user.username}!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":
        identifier = (request.form.get("identifier") or "").strip()
        password = request.form.get("password") or ""
        remember = bool(request.form.get("remember"))

        user = User.query.filter(
            (User.username == identifier) | (User.email == identifier.lower())
        ).first()

        if user and user.check_password(password):
            login_user(user, remember=remember)
            flash(f"Welcome back, {user.username}!", "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("main.dashboard"))

        flash("Invalid username/email or password.", "error")
        return render_template("login.html", identifier=identifier)

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.index"))


@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        action = request.form.get("action")

        if action == "update_profile":
            bio = (request.form.get("bio") or "").strip()[:280]
            current_user.bio = bio
            db.session.commit()
            flash("Profile updated successfully.", "success")

        elif action == "change_password":
            current_password = request.form.get("current_password") or ""
            new_password = request.form.get("new_password") or ""
            confirm_new_password = request.form.get("confirm_new_password") or ""

            if not current_user.check_password(current_password):
                flash("Current password is incorrect.", "error")
            elif new_password != confirm_new_password:
                flash("New passwords do not match.", "error")
            else:
                errors = password_strength_errors(new_password, current_app.config["MIN_PASSWORD_LENGTH"])
                if errors:
                    for e in errors:
                        flash(e, "error")
                else:
                    current_user.set_password(new_password)
                    db.session.commit()
                    flash("Password changed successfully.", "success")

        elif action == "toggle_sound":
            current_user.sound_enabled = not current_user.sound_enabled
            db.session.commit()

        return redirect(url_for("auth.profile"))

    return render_template("profile.html")
