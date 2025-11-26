from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db
from models.appointment import Appointment
from models.patient import Patient
from models.treatment import Treatment
from models.doctor import Doctor

doctor = Blueprint("doctor", __name__)

# Dashboard
@doctor.route("/dashboard/<int:doctor_id>")
def dashboard(doctor_id):
    upcoming = Appointment.query.filter_by(doctor_id=doctor_id, status="Booked").all()
    return render_template("doctor/dashboard.html", appointments=upcoming, doctor_id=doctor_id)


# View Appointments
@doctor.route("/appointments/<int:doctor_id>")
def appointments(doctor_id):
    appointments = Appointment.query.filter_by(doctor_id=doctor_id).all()
    return render_template("doctor/appointments.html", appointments=appointments, doctor_id=doctor_id)


# Mark appointment as Completed (and add treatment details)
@doctor.route("/appointment/complete/<int:appointment_id>", methods=["GET", "POST"])
def complete_appointment(appointment_id):
    ap = Appointment.query.get_or_404(appointment_id)

    if request.method == "POST":
        diagnosis = request.form.get("diagnosis")
        prescription = request.form.get("prescription")
        notes = request.form.get("notes")

        new_treatment = Treatment(
            appointment_id=appointment_id,
            diagnosis=diagnosis,
            prescription=prescription,
            notes=notes
        )
        ap.status = "Completed"

        db.session.add(new_treatment)
        db.session.commit()

        flash("Appointment marked as completed!")
        return redirect(url_for("doctor.appointments", doctor_id=ap.doctor_id))

    return render_template("doctor/complete_appointment.html", appointment=ap)


# Cancel Appointment
@doctor.route("/appointment/cancel/<int:appointment_id>")
def cancel_appointment(appointment_id):
    ap = Appointment.query.get_or_404(appointment_id)
    ap.status = "Cancelled"
    db.session.commit()
    flash("Appointment has been cancelled.")
    return redirect(url_for("doctor.appointments", doctor_id=ap.doctor_id))


# View Patient History
@doctor.route("/patient/history/<int:patient_id>/<int:doctor_id>")
def patient_history(patient_id, doctor_id):
    patient = Patient.query.get_or_404(patient_id)
    history = Treatment.query.join(Appointment).filter(Appointment.patient_id == patient_id).all()
    return render_template(
        "doctor/patient_history.html",
        patient=patient,
        history=history,
        doctor_id=doctor_id
    )


# Set Availability for the next 7 days
@doctor.route("/availability/<int:doctor_id>", methods=["GET", "POST"])
def availability(doctor_id):
    doc = Doctor.query.get_or_404(doctor_id)

    if request.method == "POST":
        doc.availability = request.form.get("availability")  # Could be stored as JSON, CSV, etc.
        db.session.commit()
        flash("Availability updated!")
        return redirect(url_for("doctor.dashboard", doctor_id=doctor_id))

    return render_template("doctor/availability.html", doctor=doc)
