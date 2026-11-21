from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from ..extensions import db
from ..models import Doctor, Patient, User


auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


def _redirect_home():
    if current_user.role == "doctor":
        return redirect(url_for("doctor.dashboard"))
    return redirect(url_for("patient.home"))


def _validate_registration(email, password, confirm, full_name):
    if not email or "@" not in email:
        return "Correo electrónico no válido."
    if User.query.filter_by(email=email).first():
        return "Ese correo ya está registrado."
    if len(password) < 8:
        return "La contraseña debe tener al menos 8 caracteres."
    if password != confirm:
        return "Las contraseñas no coinciden."
    if not full_name:
        return "El nombre completo es obligatorio."
    return None


@auth_bp.get("/login")
def login():
    if current_user.is_authenticated:
        return _redirect_home()
    return render_template("auth/login.html")


@auth_bp.post("/login")
def login_post():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        flash("Correo o contraseña incorrectos.", "error")
        return render_template("auth/login.html", email=email)
    login_user(user)
    return _redirect_home()


@auth_bp.get("/registro/doctor")
def register_doctor():
    if current_user.is_authenticated:
        return _redirect_home()
    return render_template("auth/register_doctor.html")


@auth_bp.post("/registro/doctor")
def register_doctor_post():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    confirm = request.form.get("confirm_password", "")
    full_name = request.form.get("full_name", "").strip()
    license_number = request.form.get("license_number", "").strip() or None
    specialty = request.form.get("specialty", "").strip() or None

    error = _validate_registration(email, password, confirm, full_name)
    if error:
        flash(error, "error")
        return render_template(
            "auth/register_doctor.html",
            email=email,
            full_name=full_name,
            license_number=license_number,
            specialty=specialty,
        )

    user = User(email=email, role="doctor")
    user.set_password(password)
    db.session.add(user)
    db.session.flush()
    db.session.add(
        Doctor(
            user_id=user.id,
            full_name=full_name,
            license_number=license_number,
            specialty=specialty,
        )
    )
    db.session.commit()
    flash("Cuenta de médico creada exitosamente. Inicia sesión.", "success")
    return redirect(url_for("auth.login"))


@auth_bp.get("/registro/paciente")
def register_patient():
    if current_user.is_authenticated:
        return _redirect_home()
    doctors = Doctor.query.order_by(Doctor.full_name).all()
    return render_template(
        "auth/register_patient.html",
        doctors=doctors,
        now_date=datetime.utcnow().strftime("%Y-%m-%d"),
    )


@auth_bp.post("/registro/paciente")
def register_patient_post():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")
    confirm = request.form.get("confirm_password", "")
    full_name = request.form.get("full_name", "").strip()
    dob_raw = request.form.get("date_of_birth", "").strip()
    sex = request.form.get("sex", "").strip() or None
    phone = request.form.get("phone", "").strip() or None
    weight_raw = request.form.get("weight_kg", "").strip().replace(",", ".")
    height_raw = request.form.get("height_cm", "").strip()
    doctor_id_raw = request.form.get("doctor_id", "").strip()

    error = _validate_registration(email, password, confirm, full_name)
    if error:
        doctors = Doctor.query.order_by(Doctor.full_name).all()
        flash(error, "error")
        return render_template(
            "auth/register_patient.html",
            doctors=doctors,
            email=email,
            full_name=full_name,
            date_of_birth=dob_raw,
            now_date=datetime.utcnow().strftime("%Y-%m-%d"),
        )

    date_of_birth = None
    if dob_raw:
        try:
            date_of_birth = datetime.strptime(dob_raw, "%Y-%m-%d").date()
        except ValueError:
            pass

    doctor_id = int(doctor_id_raw) if doctor_id_raw.isdigit() else None

    try:
        weight_kg = float(weight_raw) if weight_raw else None
    except ValueError:
        weight_kg = None
    height_cm = int(height_raw) if height_raw.isdigit() else None

    user = User(email=email, role="patient")
    user.set_password(password)
    db.session.add(user)
    db.session.flush()
    db.session.add(
        Patient(
            user_id=user.id,
            doctor_id=doctor_id,
            full_name=full_name,
            date_of_birth=date_of_birth,
            sex=sex,
            phone=phone,
            weight_kg=weight_kg,
            height_cm=height_cm,
        )
    )
    db.session.commit()
    flash("Cuenta de paciente creada exitosamente. Inicia sesión.", "success")
    return redirect(url_for("auth.login"))


@auth_bp.get("/salir")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
