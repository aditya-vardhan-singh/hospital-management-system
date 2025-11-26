from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db
from models.patient import Patient
from models.doctor import Doctor
from models.department import Department
from models.appointment import Appointment
from datetime import datetime

patient = Blueprint("patient", __name__)


# -------------------------------------------------
# Patient Dashboard
# -------------------------------------------------
@patient.route("/dashboard/<int:patient_id>")
def dashboard(patient_id):
    patient_data = Patient.query.get_or_404(patient_id)
    departments = Department.query.all()
    upcoming = Appointment.query.filter_by(patient_id=patient_id, status="Booked").all()

    return render_template(
        "patient/dashboard.html",
        patient=patient_data,
        departments=departments,
        upcoming=upcoming
    )


# -------------------------------------------------
# Search Doctor by Specialization
# -------------------------------------------------
@patient.route("/search/<int:patient_id>", methods=["GET", "POST"])
def search_doctor(patient_id):
    doctors = []
    if request.method == "POST":
        specialization = request.form.get("specialization")
        doctors = Doctor.query.filter(Doctor.specialization.contains(specialization)).all()

    return render_template("patient/search_doctor.html", doctors=doctors, patient_id=patient_id)


# -------------------------------------------------
# View Doctor Profile & Availability
# -------------------------------------------------
@patient.route("/doctor/<int:doctor_id>/<int:patient_id>")
def doctor_profile(doctor_id, patient_id):
    doc = Doctor.query.get_or_404(doctor_id)
    return render_template("patient/doctor_profile.html", doctor=doc, patient_id=patient_id)


# -------------------------------------------------
# Book Appointment
# -------------------------------------------------
@patient.route("/appointment/book/<int:doctor_id>/<int:patient_id>", methods=["GET", "POST"])
def book_appointment(doctor_id, patient_id):
    if request.method == "POST":
        ap_date = request.form.get("date")
        ap_time = request.form.get("time")

        # Prevent double booking
        exists = Appointment.query.filter_by(
            doctor_id=doctor_id,
            date=ap_date,
            time=ap_time,
            status="Booked"
        ).first()

        if exists:
            flash("This slot is already booked!", "danger")
            return redirect(url_for("patient.doctor_profile", doctor_id=doctor_id, patient_id=patient_id))

        new_ap = Appointment(
            doctor_id=doctor_id,
            patient_id=patient_id,
            date=ap_date,
            time=ap_time,
            status="Booked"
        )
        db.session.add(new_ap)
        db.session.commit()

        flash("Appointment booked successfully!", "success")
        return redirect(url_for("patient.dashboard", patient_id=patient_id))

    doc = Doctor.query.get_or_404(doctor_id)
    return render_template("patient/book_appointment.html", doctor=doc, patient_id=patient_id)


# -------------------------------------------------
# Cancel Appointment
# -------------------------------------------------
@patient.route("/appointment/cancel/<int:appointment_id>/<int:patient_id>")
def cancel_appointment(appointment_id, patient_id):
    ap = Appointment.query.get_or_404(appointment_id)
    ap.status = "Cancelled"
    db.session.commit()
    flash("Appointment cancelled.")
    return redirect(url_for("patient.dashboard", patient_id=patient_id))


# -------------------------------------------------
# Appointment History
# -------------------------------------------------
@patient.route("/history/<int:patient_id>")
def history(patient_id):
    all_appointments = Appointment.query.filter_by(patient_id=patient_id).all()
    return render_template("patient/history.html", appointments=all_appointments, patient_id=patient_id)


# -------------------------------------------------
# Edit Profile
# -------------------------------------------------
@patient.route("/profile/<int:patient_id>", methods=["GET", "POST"])
def profile(patient_id):
    patient_data = Patient.query.get_or_404(patient_id)

    if request.method == "POST":
        patient_data.name = request.form.get("name")
        patient_data.email = request.form.get("email")
        patient_data.phone = request.form.get("phone")
        patient_data.address = request.form.get("address")

        db.session.commit()
        flash("Profile updated successfully!", "success")
        return redirect(url_for("patient.dashboard", patient_id=patient_id))

    return render_template("patient/profile.html", patient=patient_data)
