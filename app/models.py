from datetime import date as date_type, datetime

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from .extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(200), nullable=False, unique=True, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'doctor' | 'patient'
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    doctor = db.relationship("Doctor", back_populates="user", uselist=False)
    patient = db.relationship("Patient", back_populates="user", uselist=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    @property
    def profile(self):
        return self.doctor if self.role == "doctor" else self.patient


class Doctor(db.Model):
    __tablename__ = "doctors"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True)
    full_name = db.Column(db.String(200), nullable=False)
    license_number = db.Column(db.String(80), nullable=True)
    specialty = db.Column(db.String(120), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    user = db.relationship("User", back_populates="doctor")
    patients = db.relationship("Patient", back_populates="doctor")


class Patient(db.Model):
    __tablename__ = "patients"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, unique=True)
    doctor_id = db.Column(db.Integer, db.ForeignKey("doctors.id"), nullable=True)
    full_name = db.Column(db.String(200), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=True)
    age = db.Column(db.Integer, nullable=True)  # fallback for patients without date_of_birth
    sex = db.Column(db.String(40), nullable=True)
    phone = db.Column(db.String(40), nullable=True)
    weight_kg = db.Column(db.Float, nullable=True)
    height_cm = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    user = db.relationship("User", back_populates="patient")
    doctor = db.relationship("Doctor", back_populates="patients")

    @property
    def computed_age(self):
        if self.date_of_birth:
            today = date_type.today()
            dob = self.date_of_birth
            return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        return self.age
    evaluations = db.relationship(
        "Evaluation",
        back_populates="patient",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class Disease(db.Model):
    __tablename__ = "diseases"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(160), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=False)
    medical_disclaimer = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


class Symptom(db.Model):
    __tablename__ = "symptoms"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(80), nullable=False, unique=True, index=True)
    name = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(80), nullable=False)
    weight = db.Column(db.Integer, nullable=False, default=0)
    is_red_flag = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


class RiskFactor(db.Model):
    __tablename__ = "risk_factors"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(80), nullable=False, unique=True, index=True)
    name = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=False)
    weight = db.Column(db.Integer, nullable=False, default=0)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)


class Evaluation(db.Model):
    __tablename__ = "evaluations"

    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey("patients.id"), nullable=True)
    patient_alias = db.Column(db.String(120), nullable=True)
    age = db.Column(db.Integer, nullable=True)
    sex = db.Column(db.String(40), nullable=True)
    chest_pain_duration_minutes = db.Column(db.Integer, nullable=True)
    risk_level = db.Column(db.String(20), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    recommendation = db.Column(db.Text, nullable=False)
    explanation = db.Column(db.Text, nullable=False)
    fired_rules = db.Column(db.JSON, nullable=False, default=list)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    patient = db.relationship("Patient", back_populates="evaluations")
    symptoms = db.relationship(
        "EvaluationSymptom",
        back_populates="evaluation",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    risk_factors = db.relationship(
        "EvaluationRiskFactor",
        back_populates="evaluation",
        cascade="all, delete-orphan",
        lazy="selectin",
    )


class EvaluationSymptom(db.Model):
    __tablename__ = "evaluation_symptoms"

    id = db.Column(db.Integer, primary_key=True)
    evaluation_id = db.Column(
        db.Integer, db.ForeignKey("evaluations.id"), nullable=False, index=True
    )
    symptom_id = db.Column(db.Integer, db.ForeignKey("symptoms.id"), nullable=False)
    answer = db.Column(db.String(20), nullable=False)
    severity = db.Column(db.Integer, nullable=True)

    evaluation = db.relationship("Evaluation", back_populates="symptoms")
    symptom = db.relationship("Symptom")


class EvaluationRiskFactor(db.Model):
    __tablename__ = "evaluation_risk_factors"

    id = db.Column(db.Integer, primary_key=True)
    evaluation_id = db.Column(
        db.Integer, db.ForeignKey("evaluations.id"), nullable=False, index=True
    )
    risk_factor_id = db.Column(db.Integer, db.ForeignKey("risk_factors.id"), nullable=False)
    answer = db.Column(db.String(20), nullable=False)

    evaluation = db.relationship("Evaluation", back_populates="risk_factors")
    risk_factor = db.relationship("RiskFactor")
