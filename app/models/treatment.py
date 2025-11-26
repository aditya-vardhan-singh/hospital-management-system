from . import db
from datetime import datetime

class Treatment(db.Model):
    __tablename__ = "treatments"

    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(db.Integer, db.ForeignKey("patients.id"), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey("doctors.id"), nullable=False)
    appointment_id = db.Column(db.Integer, db.ForeignKey("appointments.id"))

    diagnosis = db.Column(db.String(255), nullable=False)
    treatment_notes = db.Column(db.Text, nullable=False)
    prescribed_medicines = db.Column(db.String(255))   # simple comma-separated list

    date = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    patient = db.relationship("Patient", backref="treatments")
    doctor = db.relationship("Doctor", backref="treatments")
    appointment = db.relationship("Appointment", foreign_keys="Treatment.appointment_id", uselist=False)

    def __repr__(self):
        return f"<Treatment {self.id} - Patient {self.patient_id}>"
