from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from flask_login import current_user

#Se importa Flask y sus dependecias para poder hacer lo sigueinte:
#Blueprint: Nos pemite crear grupos de rutas para rutas principales
#Jsonify: Nos pemite regresar respuesta del lado del server en formato json
#render_template: muestra recursos html
#request: Permite leer los datos que tengan desde un formulario o json
#redirect: redirife al usuario a otra pagina
#url_for: Genera rutas automaticamente
#current_user: representa al usuario que inició sesión

from .extensions import db
from .inference_engine import evaluate_iam
from .models import Evaluation, EvaluationRiskFactor, EvaluationSymptom, RiskFactor, Symptom
from .seed_data import DISCLAIMER

#Importamos del motor de inferencia la función de evaluate_iam
#son modelos/tablas de la base de datos
main_bp = Blueprint("main", __name__)
#creamos un grupo de rutas llamado "main"


def _catalog():
    symptoms = Symptom.query.order_by(Symptom.category, Symptom.id).all()
    risk_factors = RiskFactor.query.order_by(RiskFactor.id).all()
    return symptoms, risk_factors
#Esta función consulta a la base de datos, para obtener lista de sintomas, lista de factores de riesgo

def _answer(value):
    return value if value in {"yes", "no", "unknown"} else "no"
#con esta función validamos respuestas, todo lo que no cumpla con nuestra regla será reconocido como un "no"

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
    #esta función nos ayuda a guardar los datos obtenidos de la evaluacición en nuestra base de datos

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
#aqui confirmamos para guardar definitivamente en la base de datos, despues devuelve la evaluaciaón creada

@main_bp.get("/")
def index():
    if current_user.is_authenticated:
        if current_user.role == "doctor":
            return redirect(url_for("doctor.dashboard"))
        return redirect(url_for("patient.home"))
    return render_template("landing.html")
#esta ruta se ejecuta cuando alguien entra en la pagina inicial, si el usuario ya se autenticó determina si es doctor o paciente, según el current_user le dovolvera la vista ya sea en el dashboard o en home 

@main_bp.post("/api/evaluations")
def api_create_evaluation():
    payload = request.get_json(silent=True) or {}
    symptoms, risk_factors = _catalog()
    symptom_answers = {
        s.code: _answer((payload.get("symptoms") or {}).get(s.code)) for s in symptoms
    }
    factor_answers = {
        f.code: _answer((payload.get("risk_factors") or {}).get(f.code)) for f in risk_factors
    }
    extra_data = payload.get("extra_data") or {}
    result = evaluate_iam(symptom_answers, factor_answers, extra_data)
    evaluation = _save_evaluation(result, symptom_answers, factor_answers, extra_data, symptoms, risk_factors)
    return jsonify({"id": evaluation.id, **result}), 201
#esta ruta sirve para crear nueva evaluaciaciones, también considerar que la función no permite crear la evaluación de tipo post
#en la lunea 96 retornamos un formato json con valores del resultado de la evaluación

@main_bp.get("/api/evaluations/<int:evaluation_id>")
def api_get_evaluation(evaluation_id):
    evaluation = db.get_or_404(Evaluation, evaluation_id)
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
#esta ruta busca una evaluación por id, despues retorna los valores del json de dicha evaluación


@main_bp.get("/api/symptoms")
def api_symptoms():
    symptoms = Symptom.query.order_by(Symptom.category, Symptom.id).all()
    return jsonify(
        [
            {
                "id": s.id,
                "code": s.code,
                "name": s.name,
                "description": s.description,
                "category": s.category,
                "weight": s.weight,
                "is_red_flag": s.is_red_flag,
            }
            for s in symptoms
        ]
    )
#esta ruta devuelve todos los sintomas disponibles

@main_bp.get("/api/risk-factors")
def api_risk_factors():
    factors = RiskFactor.query.order_by(RiskFactor.id).all()
    return jsonify(
        [
            {
                "id": f.id,
                "code": f.code,
                "name": f.name,
                "description": f.description,
                "weight": f.weight,
            }
            for f in factors
        ]
    )
#esta ruta devuelve todos los factores de riesgo