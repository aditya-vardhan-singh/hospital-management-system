from . import db
from datetime import datetime

class Appointment(db.Model):
    __tablename__ = "appointments"

    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(db.Integer, db.ForeignKey("patients.id"), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey("doctors.id"), nullable=False)

    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)

    # Booked / Completed / Cancelled
    status = db.Column(
        db.String(20),
        nullable=False,
        default="Booked"
    )

    treatment = db.relationship("Treatment", uselist=False, foreign_keys="Treatment.appointment_id")

    __table_args__ = (
        db.UniqueConstraint(
            'doctor_id',
            'date',
            'time',
            name='unique_appointment_slot'
        ),
    )

    def __repr__(self):
        return f"<Appointment {self.id}>"
