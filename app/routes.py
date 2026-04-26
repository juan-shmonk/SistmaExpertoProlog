from flask import Blueprint, jsonify, redirect, render_template, request, url_for

from .extensions import db
from .inference_engine import evaluate_iam
from .models import Evaluation, EvaluationRiskFactor, EvaluationSymptom, RiskFactor, Symptom
from .seed_data import DISCLAIMER


main_bp = Blueprint("main", __name__)


def _catalog():
    symptoms = Symptom.query.order_by(Symptom.category, Symptom.id).all()
    risk_factors = RiskFactor.query.order_by(RiskFactor.id).all()
    return symptoms, risk_factors


def _answer(value):
    return value if value in {"yes", "no", "unknown"} else "unknown"


def _form_payload():
    symptoms, risk_factors = _catalog()
    symptom_answers = {
        symptom.code: _answer(request.form.get(f"symptom_{symptom.code}"))
        for symptom in symptoms
    }
    factor_answers = {
        factor.code: _answer(request.form.get(f"risk_{factor.code}"))
        for factor in risk_factors
    }
    extra_data = {
        "patient_alias": request.form.get("patient_alias") or None,
        "age": request.form.get("age") or None,
        "sex": request.form.get("sex") or None,
        "chest_pain_duration_minutes": request.form.get("chest_pain_duration_minutes") or None,
    }
    return symptom_answers, factor_answers, extra_data, symptoms, risk_factors


def _save_evaluation(result, symptom_answers, factor_answers, extra_data, symptoms, risk_factors):
    evaluation = Evaluation(
        patient_alias=extra_data.get("patient_alias"),
        age=int(extra_data["age"]) if str(extra_data.get("age") or "").isdigit() else None,
        sex=extra_data.get("sex"),
        chest_pain_duration_minutes=(
            int(extra_data["chest_pain_duration_minutes"])
            if str(extra_data.get("chest_pain_duration_minutes") or "").isdigit()
            else None
        ),
        risk_level=result["risk_level"],
        score=result["score"],
        recommendation=result["recommendation"],
        explanation=result["explanation"],
        fired_rules=result["fired_rules"],
    )
    db.session.add(evaluation)
    db.session.flush()

    for symptom in symptoms:
        db.session.add(
            EvaluationSymptom(
                evaluation_id=evaluation.id,
                symptom_id=symptom.id,
                answer=symptom_answers.get(symptom.code, "unknown"),
            )
        )

    for factor in risk_factors:
        db.session.add(
            EvaluationRiskFactor(
                evaluation_id=evaluation.id,
                risk_factor_id=factor.id,
                answer=factor_answers.get(factor.code, "unknown"),
            )
        )

    db.session.commit()
    return evaluation


@main_bp.get("/")
def index():
    return render_template("index.html", disclaimer=DISCLAIMER)


@main_bp.get("/evaluacion")
def evaluation_form():
    symptoms, risk_factors = _catalog()
    return render_template(
        "evaluacion.html",
        symptoms=symptoms,
        risk_factors=risk_factors,
        disclaimer=DISCLAIMER,
    )


@main_bp.post("/evaluacion")
def submit_evaluation():
    symptom_answers, factor_answers, extra_data, symptoms, risk_factors = _form_payload()
    result = evaluate_iam(symptom_answers, factor_answers, extra_data)
    evaluation = _save_evaluation(
        result, symptom_answers, factor_answers, extra_data, symptoms, risk_factors
    )
    return redirect(url_for("main.result", evaluation_id=evaluation.id))


@main_bp.get("/resultado/<int:evaluation_id>")
def result(evaluation_id):
    evaluation = Evaluation.query.get_or_404(evaluation_id)
    return render_template("resultado.html", evaluation=evaluation, disclaimer=DISCLAIMER)


@main_bp.get("/historial")
def history():
    evaluations = Evaluation.query.order_by(Evaluation.created_at.desc()).limit(50).all()
    return render_template("historial.html", evaluations=evaluations, disclaimer=DISCLAIMER)


@main_bp.get("/informacion-iam")
def iam_info():
    return render_template("index.html", disclaimer=DISCLAIMER, show_info=True)


@main_bp.get("/aviso-medico")
def medical_notice():
    return render_template("index.html", disclaimer=DISCLAIMER, show_notice=True)


@main_bp.post("/api/evaluations")
def api_create_evaluation():
    payload = request.get_json(silent=True) or {}
    symptoms, risk_factors = _catalog()
    symptom_answers = {
        symptom.code: _answer((payload.get("symptoms") or {}).get(symptom.code))
        for symptom in symptoms
    }
    factor_answers = {
        factor.code: _answer((payload.get("risk_factors") or {}).get(factor.code))
        for factor in risk_factors
    }
    extra_data = payload.get("extra_data") or {}
    result = evaluate_iam(symptom_answers, factor_answers, extra_data)
    evaluation = _save_evaluation(
        result, symptom_answers, factor_answers, extra_data, symptoms, risk_factors
    )
    return jsonify({"id": evaluation.id, **result}), 201


@main_bp.get("/api/evaluations/<int:evaluation_id>")
def api_get_evaluation(evaluation_id):
    evaluation = Evaluation.query.get_or_404(evaluation_id)
    return jsonify(
        {
            "id": evaluation.id,
            "patient_alias": evaluation.patient_alias,
            "age": evaluation.age,
            "sex": evaluation.sex,
            "chest_pain_duration_minutes": evaluation.chest_pain_duration_minutes,
            "risk_level": evaluation.risk_level,
            "score": evaluation.score,
            "recommendation": evaluation.recommendation,
            "explanation": evaluation.explanation,
            "fired_rules": evaluation.fired_rules,
            "created_at": evaluation.created_at.isoformat(),
        }
    )


@main_bp.get("/api/symptoms")
def api_symptoms():
    symptoms = Symptom.query.order_by(Symptom.category, Symptom.id).all()
    return jsonify(
        [
            {
                "id": item.id,
                "code": item.code,
                "name": item.name,
                "description": item.description,
                "category": item.category,
                "weight": item.weight,
                "is_red_flag": item.is_red_flag,
            }
            for item in symptoms
        ]
    )


@main_bp.get("/api/risk-factors")
def api_risk_factors():
    factors = RiskFactor.query.order_by(RiskFactor.id).all()
    return jsonify(
        [
            {
                "id": item.id,
                "code": item.code,
                "name": item.name,
                "description": item.description,
                "weight": item.weight,
            }
            for item in factors
        ]
    )
