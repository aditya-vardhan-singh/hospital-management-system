from flask import Flask
from models import db
from werkzeug.security import generate_password_hash

# Create app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = "supersecretkey"     # Change if needed

# Setup database
db.init_app(app)

# Register blueprints
from routes.auth import auth
from routes.admin import admin
from routes.doctor import doctor
from routes.patient import patient

app.register_blueprint(auth)
app.register_blueprint(admin, url_prefix="/admin")
app.register_blueprint(doctor, url_prefix="/doctor")
app.register_blueprint(patient, url_prefix="/patient")


# Auto create DB and default admin
with app.app_context():
    db.create_all()

    # Create default admin if missing
    from models.admin import Admin
    if not Admin.query.first():
        default_admin = Admin(
            name="Admin",
            email="admin@hospital.com",
            password_hash=generate_password_hash("admin123")
        )
        db.session.add(default_admin)
        db.session.commit()
        print("Default Admin Created")


if __name__ == "__main__":
    app.run(debug=True)
