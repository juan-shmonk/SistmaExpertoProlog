from datetime import datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from ..extensions import db
from ..inference_engine import evaluate_iam
from ..models import Doctor, Evaluation, EvaluationRiskFactor, EvaluationSymptom, RiskFactor, Symptom
from ..seed_data import DISCLAIMER


patient_bp = Blueprint("patient", __name__, url_prefix="/paciente")

RISK_FACTORS_ALLOW_UNKNOWN = {
    "hypertension",
    "diabetes",
    "high_cholesterol",
    "previous_cardiovascular_disease",
    "previous_heart_attack",
    "family_history",
}


def _require_patient():
    if current_user.role != "patient":
        abort(403)


def _catalog():
    symptoms = Symptom.query.order_by(Symptom.category, Symptom.id).all()
    risk_factors = RiskFactor.query.order_by(RiskFactor.id).all()
    return symptoms, risk_factors


def _answer(value):
    return value if value in {"yes", "no", "unknown"} else "no"


def _prefilled_factors(patient, weight_kg_override=None):
    """
    Calcula automáticamente los factores de riesgo que pueden determinarse
    a partir del perfil del paciente, sin necesidad de preguntarle.

    Retorna:
        prefilled (dict): código del factor → 'yes' | 'no'
        bmi       (float | None): IMC calculado, o None si no hay datos
    """
    prefilled = {}
    bmi = None

    age = patient.computed_age
    if age is not None:
        prefilled["advanced_age"] = "yes" if age >= 65 else "no"

    weight = weight_kg_override if weight_kg_override is not None else patient.weight_kg
    if weight and patient.height_cm and patient.height_cm > 0:
        bmi = round(weight / ((patient.height_cm / 100) ** 2), 1)
        prefilled["obesity"] = "yes" if bmi >= 30 else "no"

    return prefilled, bmi


@patient_bp.get("/")
@login_required
def home():
    _require_patient()
    patient = current_user.patient
    evaluations = (
        Evaluation.query.filter_by(patient_id=patient.id)
        .order_by(Evaluation.created_at.desc())
        .limit(10)
        .all()
    )
    chart_data = None
    if len(evaluations) >= 2:
        ordered = list(reversed(evaluations))
        chart_data = {
            "labels": [e.created_at.strftime("%d/%m/%y") for e in ordered],
            "scores": [e.score for e in ordered],
            "levels": {
                "ALTO":  sum(1 for e in evaluations if e.risk_level == "ALTO"),
                "MEDIO": sum(1 for e in evaluations if e.risk_level == "MEDIO"),
                "BAJO":  sum(1 for e in evaluations if e.risk_level == "BAJO"),
            },
        }
    return render_template(
        "patient/inicio.html",
        patient=patient,
        evaluations=evaluations,
        chart_data=chart_data,
        disclaimer=DISCLAIMER,
    )


@patient_bp.get("/evaluacion")
@login_required
def evaluation_form():
    _require_patient()
    patient = current_user.patient
    symptoms, risk_factors = _catalog()
    prefilled, patient_bmi = _prefilled_factors(patient)
    return render_template(
        "patient/evaluacion.html",
        patient=patient,
        symptoms=symptoms,
        risk_factors=risk_factors,
        prefilled=prefilled,
        prefilled_keys=set(prefilled.keys()),
        patient_bmi=patient_bmi,
        disclaimer=DISCLAIMER,
        has_height=patient.height_cm is not None,
        risk_factors_allow_unknown=RISK_FACTORS_ALLOW_UNKNOWN,
    )


@patient_bp.post("/evaluacion")
@login_required
def submit_evaluation():
    _require_patient()
    patient = current_user.patient
    symptoms, risk_factors = _catalog()

    symptom_answers = {
        s.code: _answer(request.form.get(f"symptom_{s.code}")) for s in symptoms
    }

    # Update weight if patient provided a new value in the form
    weight_override = None
    weight_raw = request.form.get("current_weight_kg", "").strip().replace(",", ".")
    if weight_raw:
        try:
            new_weight = round(float(weight_raw), 1)
            if 20 <= new_weight <= 300:
                weight_override = new_weight
                if patient.weight_kg != new_weight:
                    patient.weight_kg = new_weight
        except ValueError:
            pass

    # Para factores pre-determinados usamos el valor calculado, no el formulario
    prefilled, _ = _prefilled_factors(patient, weight_kg_override=weight_override)
    factor_answers = {}
    for f in risk_factors:
        if f.code in prefilled:
            factor_answers[f.code] = prefilled[f.code]
        else:
            factor_answers[f.code] = _answer(request.form.get(f"risk_{f.code}"))

    duration_raw = request.form.get("chest_pain_duration_minutes") or None
    extra_data = {
        "age": patient.computed_age,
        "sex": patient.sex,
        "chest_pain_duration_minutes": duration_raw,
    }

    result = evaluate_iam(symptom_answers, factor_answers, extra_data)

    evaluation = Evaluation(
        patient_id=patient.id,
        patient_alias=patient.full_name,
        age=patient.computed_age,
        sex=patient.sex,
        chest_pain_duration_minutes=(
            int(duration_raw) if str(duration_raw or "").isdigit() else None
        ),
        risk_level=result["risk_level"],
        score=result["score"],
        recommendation=result["recommendation"],
        explanation=result["explanation"],
        fired_rules=result["fired_rules"],
    )
    db.session.add(evaluation)
    db.session.flush()

    for s in symptoms:
        db.session.add(
            EvaluationSymptom(
                evaluation_id=evaluation.id,
                symptom_id=s.id,
                answer=symptom_answers.get(s.code, "unknown"),
            )
        )
    for f in risk_factors:
        db.session.add(
            EvaluationRiskFactor(
                evaluation_id=evaluation.id,
                risk_factor_id=f.id,
                answer=factor_answers.get(f.code, "unknown"),
            )
        )

    db.session.commit()
    return redirect(url_for("patient.result", evaluation_id=evaluation.id))


@patient_bp.get("/resultado/<int:evaluation_id>")
@login_required
def result(evaluation_id):
    _require_patient()
    patient = current_user.patient
    evaluation = Evaluation.query.filter_by(
        id=evaluation_id, patient_id=patient.id
    ).first_or_404()
    return render_template(
        "patient/resultado.html", evaluation=evaluation, disclaimer=DISCLAIMER
    )


@patient_bp.get("/perfil")
@login_required
def profile():
    _require_patient()
    patient = current_user.patient
    doctors = Doctor.query.order_by(Doctor.full_name).all()
    bmi = None
    if patient.weight_kg and patient.height_cm and patient.height_cm > 0:
        bmi = round(patient.weight_kg / ((patient.height_cm / 100) ** 2), 1)
    now_date = datetime.utcnow().strftime("%Y-%m-%d")
    return render_template("patient/perfil.html", patient=patient, doctors=doctors, bmi=bmi, now_date=now_date)


@patient_bp.post("/perfil")
@login_required
def profile_post():
    _require_patient()
    patient = current_user.patient

    full_name = request.form.get("full_name", "").strip()
    if not full_name:
        flash("El nombre completo es obligatorio.", "error")
        return redirect(url_for("patient.profile"))

    dob_raw = request.form.get("date_of_birth", "").strip()
    date_of_birth = None
    if dob_raw:
        try:
            date_of_birth = datetime.strptime(dob_raw, "%Y-%m-%d").date()
        except ValueError:
            flash("Fecha de nacimiento no válida.", "error")
            return redirect(url_for("patient.profile"))

    sex = request.form.get("sex", "").strip() or None
    phone = request.form.get("phone", "").strip() or None

    weight_raw = request.form.get("weight_kg", "").strip().replace(",", ".")
    try:
        weight_kg = round(float(weight_raw), 1) if weight_raw else None
        if weight_kg is not None and not (20 <= weight_kg <= 300):
            weight_kg = patient.weight_kg
    except ValueError:
        weight_kg = patient.weight_kg

    height_raw = request.form.get("height_cm", "").strip()
    height_cm = int(height_raw) if height_raw.isdigit() else patient.height_cm

    doctor_id_raw = request.form.get("doctor_id", "").strip()
    doctor_id = int(doctor_id_raw) if doctor_id_raw.isdigit() else None

    patient.full_name = full_name
    patient.date_of_birth = date_of_birth
    patient.sex = sex
    patient.phone = phone
    patient.weight_kg = weight_kg
    patient.height_cm = height_cm
    patient.doctor_id = doctor_id

    db.session.commit()
    flash("Perfil actualizado correctamente.", "success")
    return redirect(url_for("patient.profile"))
