from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .admin import Admin
from .doctor import Doctor
from .patient import Patient
from .appointment import Appointment
from .department import Department
from .treatment import Treatment
