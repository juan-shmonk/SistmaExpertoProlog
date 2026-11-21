from flask import Blueprint, abort, render_template
from flask_login import current_user, login_required

from ..extensions import db
from ..models import Evaluation, Patient
from ..seed_data import DISCLAIMER


def _build_chart_data(evaluations):
    ordered = list(reversed(evaluations))
    return {
        "labels": [e.created_at.strftime("%d/%m/%y") for e in ordered],
        "scores": [e.score for e in ordered],
        "levels": {
            "ALTO":  sum(1 for e in evaluations if e.risk_level == "ALTO"),
            "MEDIO": sum(1 for e in evaluations if e.risk_level == "MEDIO"),
            "BAJO":  sum(1 for e in evaluations if e.risk_level == "BAJO"),
        },
    }


doctor_bp = Blueprint("doctor", __name__, url_prefix="/doctor")


def _require_doctor():
    if current_user.role != "doctor":
        abort(403)


@doctor_bp.get("/")
@login_required
def dashboard():
    _require_doctor()
    doctor = current_user.doctor
    patient_ids = [p.id for p in doctor.patients]

    evaluations = (
        Evaluation.query.filter(Evaluation.patient_id.in_(patient_ids))
        .order_by(Evaluation.created_at.desc())
        .all()
        if patient_ids
        else []
    )

    return render_template(
        "doctor/dashboard.html",
        doctor=doctor,
        total_patients=len(doctor.patients),
        total_evals=len(evaluations),
        alto_count=sum(1 for e in evaluations if e.risk_level == "ALTO"),
        medio_count=sum(1 for e in evaluations if e.risk_level == "MEDIO"),
        bajo_count=sum(1 for e in evaluations if e.risk_level == "BAJO"),
        recent=evaluations[:10],
    )


@doctor_bp.get("/pacientes")
@login_required
def patients():
    _require_doctor()
    doctor = current_user.doctor
    patient_list = (
        Patient.query.filter_by(doctor_id=doctor.id).order_by(Patient.full_name).all()
    )
    return render_template("doctor/patients.html", doctor=doctor, patients=patient_list)


@doctor_bp.get("/pacientes/<int:patient_id>")
@login_required
def patient_detail(patient_id):
    _require_doctor()
    doctor = current_user.doctor
    patient = Patient.query.filter_by(id=patient_id, doctor_id=doctor.id).first_or_404()
    evaluations = (
        Evaluation.query.filter_by(patient_id=patient.id)
        .order_by(Evaluation.created_at.desc())
        .all()
    )
    return render_template(
        "doctor/patient_detail.html",
        doctor=doctor,
        patient=patient,
        evaluations=evaluations,
        chart_data=_build_chart_data(evaluations),
        disclaimer=DISCLAIMER,
    )


@doctor_bp.get("/evaluaciones/<int:evaluation_id>")
@login_required
def evaluation_result(evaluation_id):
    _require_doctor()
    evaluation = db.get_or_404(Evaluation, evaluation_id)
    if not evaluation.patient_id or evaluation.patient.doctor_id != current_user.doctor.id:
        abort(403)
    return render_template(
        "doctor/resultado.html",
        evaluation=evaluation,
        disclaimer=DISCLAIMER,
    )
