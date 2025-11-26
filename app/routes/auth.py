from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash, generate_password_hash
from models import db
from models.patient import Patient
from models.doctor import Doctor
from models.admin import Admin

auth = Blueprint('auth', __name__)

# -----------------------
# Patient Registration
# -----------------------
@auth.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get("name")
        contact = request.form.get("contact")
        email = request.form.get("email")
        password = request.form.get("password")

        if Patient.query.filter_by(email=email).first():
            flash("Email already registered!", "danger")
            return redirect(url_for("auth.register"))

        new_patient = Patient(
            name=name,
            contact=contact,
            email=email,
            password_hash=generate_password_hash(password)
        )

        db.session.add(new_patient)
        db.session.commit()
        flash("Registration successful!", "success")
        return redirect(url_for("auth.login"))

    return render_template("register.html")


# -----------------------
# Login (All Roles)
# -----------------------
@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        role = request.form.get('role')    # admin / doctor / patient
        email = request.form.get('email')
        password = request.form.get('password')

        user = None
        if role == "admin":
            user = Admin.query.filter_by(email=email).first()
        elif role == "doctor":
            user = Doctor.query.filter_by(email=email).first()
        elif role == "patient":
            user = Patient.query.filter_by(email=email).first()

        if not user:
            flash("User not found!", "danger")
            return redirect(url_for("auth.login"))

        if not check_password_hash(user.password_hash, password):
            flash("Incorrect password!", "danger")
            return redirect(url_for("auth.login"))

        # -----------------------
        # Manual session login
        # -----------------------
        session['user_id'] = user.id
        session['role'] = role

        flash("Login successful!", "success")

        if role == "admin":
            return redirect(url_for("admin.dashboard"))
        elif role == "doctor":
            return redirect(url_for("doctor.dashboard", doctor_id=user.id))
        else:
            return redirect(url_for("patient.dashboard", patient_id=user.id))

    return render_template("login.html")


# -----------------------
# Logout
# -----------------------
@auth.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully!", "success")
    return redirect(url_for("auth.login"))
