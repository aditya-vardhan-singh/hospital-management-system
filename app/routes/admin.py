from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from models import db
from models.doctor import Doctor
from models.patient import Patient
from models.appointment import Appointment
from models.department import Department
from models.treatment import Treatment

admin = Blueprint('admin', __name__)

# Dashboard
@admin.route('/dashboard')
def dashboard():
    doctor_count = Doctor.query.count()
    patient_count = Patient.query.count()
    appointment_count = Appointment.query.count()
    department_count = Department.query.count()
    treatment_count = Treatment.query.count()

    return render_template(
        "admin/dashboard.html",
        doctors=doctor_count,
        patients=patient_count,
        appointments=appointment_count,
        departments=department_count,
        treatments=treatment_count
    )


# ===============================
# Doctors
# ===============================

@admin.route('/doctor/add', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        name = request.form.get('name')
        specialization = request.form.get('specialization')
        email = request.form.get('email')
        password = request.form.get('password')

        new_doc = Doctor(
            name=name,
            specialization=specialization,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(new_doc)
        db.session.commit()
        flash("Doctor added successfully!")
        return redirect(url_for('admin.view_doctors'))

    return render_template("admin/doctors/add_doctor.html")


@admin.route('/doctor/view')
def view_doctors():
    doctors = Doctor.query.all()
    return render_template("admin/doctors/view_doctors.html", doctors=doctors)


@admin.route('/doctor/edit/<int:id>', methods=['GET', 'POST'])
def edit_doctor(id):
    doctor = Doctor.query.get_or_404(id)

    if request.method == 'POST':
        doctor.name = request.form.get('name')
        doctor.specialization = request.form.get('specialization')
        doctor.email = request.form.get('email')
        db.session.commit()
        flash("Doctor updated successfully!")
        return redirect(url_for('admin.view_doctors'))

    return render_template("admin/doctors/edit_doctor.html", doctor=doctor)


@admin.route('/doctor/delete/<int:id>')
def delete_doctor(id):
    doctor = Doctor.query.get_or_404(id)
    db.session.delete(doctor)
    db.session.commit()
    flash("Doctor deleted!")
    return redirect(url_for('admin.view_doctors'))


# ===============================
# Patients
# ===============================

@admin.route('/patient/add', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        gender = request.form.get('gender')
        phone = request.form.get('phone')
        email = request.form.get('email')
        password = request.form.get('password')

        # Check if email already exists
        if Patient.query.filter_by(email=email).first():
            flash("Email already registered!", "danger")
            return redirect(url_for('admin.add_patient'))

        new_patient = Patient(
            name=name,
            age=age,
            gender=gender,
            contact=phone,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(new_patient)
        db.session.commit()

        flash("Patient added successfully!")
        return redirect(url_for('admin.view_patients'))

    return render_template("admin/patients/add_patient.html")


@admin.route('/patient/view')
def view_patients():
    patients = Patient.query.all()
    return render_template("admin/patients/view_patients.html", patients=patients)


@admin.route('/patient/edit/<int:id>', methods=['GET', 'POST'])
def edit_patient(id):
    patient = Patient.query.get_or_404(id)

    if request.method == 'POST':
        patient.name = request.form.get('name')
        patient.age = request.form.get('age')
        patient.gender = request.form.get('gender')
        patient.phone = request.form.get('phone')
        db.session.commit()
        flash("Patient updated successfully!")
        return redirect(url_for('admin.view_patients'))

    return render_template("admin/patients/edit_patient.html", patient=patient)


@admin.route('/patient/delete/<int:id>')
def delete_patient(id):
    patient = Patient.query.get_or_404(id)
    db.session.delete(patient)
    db.session.commit()
    flash("Patient deleted!")
    return redirect(url_for('admin.view_patients'))


# ===============================
# Departments
# ===============================

@admin.route('/department/add', methods=['GET', 'POST'])
def add_department():
    if request.method == 'POST':
        name = request.form.get('name')
        new_dep = Department(name=name)
        db.session.add(new_dep)
        db.session.commit()
        flash("Department added successfully!")
        return redirect(url_for('admin.view_departments'))

    return render_template("admin/departments/add_department.html")


@admin.route('/department/view')
def view_departments():
    departments = Department.query.all()
    return render_template("admin/departments/view_departments.html", departments=departments)


@admin.route('/department/edit/<int:id>', methods=['GET', 'POST'])
def edit_department(id):
    dept = Department.query.get_or_404(id)

    if request.method == 'POST':
        dept.name = request.form.get('name')
        db.session.commit()
        flash("Department updated successfully!")
        return redirect(url_for('admin.view_departments'))

    return render_template("admin/departments/edit_department.html", department=dept)


@admin.route('/department/delete/<int:id>')
def delete_department(id):
    dept = Department.query.get_or_404(id)
    db.session.delete(dept)
    db.session.commit()
    flash("Department deleted!")
    return redirect(url_for('admin.view_departments'))


# ===============================
# Appointments
# ===============================

@admin.route('/appointment/view')
def view_appointments():
    appointments = Appointment.query.all()
    return render_template("admin/appointments/view_appointments.html", appointments=appointments)


@admin.route('/appointment/delete/<int:id>')
def delete_appointment(id):
    ap = Appointment.query.get_or_404(id)
    db.session.delete(ap)
    db.session.commit()
    flash("Appointment deleted!")
    return redirect(url_for('admin.view_appointments'))


# ===============================
# Treatments
# ===============================

@admin.route('/treatment/view')
def view_treatments():
    treatments = Treatment.query.all()
    return render_template("admin/treatments/view_treatments.html", treatments=treatments)


@admin.route('/treatment/delete/<int:id>')
def delete_treatment(id):
    t = Treatment.query.get_or_404(id)
    db.session.delete(t)
    db.session.commit()
    flash("Treatment deleted!")
    return redirect(url_for('admin.view_treatments'))

