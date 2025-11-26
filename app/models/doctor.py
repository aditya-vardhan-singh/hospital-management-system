from . import db

class Doctor(db.Model):
    __tablename__ = "doctors"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    specialization = db.Column(db.String(120), nullable=False)
    availability = db.Column(db.String(500), nullable=True)  # schedule for next 7 days
    department_id = db.Column(db.Integer, db.ForeignKey('departments.id'), nullable=True)

    appointments = db.relationship("Appointment", backref="doctor", lazy=True)

    def set_password(self, password):
        from werkzeug.security import generate_password_hash
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        from werkzeug.security import check_password_hash
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Doctor {self.email} - {self.specialization}>"
