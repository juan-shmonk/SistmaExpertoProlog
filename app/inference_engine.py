YES = "yes"
UNKNOWN = "unknown"
CRITICAL_WEIGHT_THRESHOLD = 15

SYMPTOM_WEIGHTS = {
    "chest_pain": 30,
    "pressure_retrosternal": 15,
    "pain_duration_10": 20,
    "radiation": 20,
    "shortness_breath": 20,
    "cold_sweat": 15,
    "nausea": 10,
    "vomiting": 10,
    "dizziness": 10,
    "syncope": 25,
    "palpitations": 10,
    "extreme_fatigue": 10,
    "pallor": 8,
    "respiratory_distress": 20,
    "epigastric_pain": 10,
    "indigestion": 10,
    "atypical_pain": 8,
    "back_jaw_shoulder_pain": 10,
}

RISK_FACTOR_WEIGHTS = {
    "advanced_age": 8,
    "hypertension": 10,
    "diabetes": 10,
    "smoking": 8,
    "high_cholesterol": 8,
    "obesity": 6,
    "previous_cardiovascular_disease": 15,
    "previous_heart_attack": 20,
    "family_history": 8,
    "sedentary_lifestyle": 6,
}

ACCOMPANYING_SYMPTOMS = [
    "cold_sweat",
    "nausea",
    "vomiting",
    "dizziness",
    "shortness_breath",
    "palpitations",
    "extreme_fatigue",
]

ATYPICAL_SYMPTOMS = [
    "epigastric_pain",
    "indigestion",
    "shortness_breath",
    "atypical_pain",
    "extreme_fatigue",
    "back_jaw_shoulder_pain",
    "palpitations",
    "syncope",
]

MODERATE_SYMPTOMS = [
    "nausea",
    "vomiting",
    "dizziness",
    "palpitations",
    "extreme_fatigue",
    "epigastric_pain",
    "indigestion",
    "back_jaw_shoulder_pain",
    "cold_sweat",
    "shortness_breath",
]

LEVE_SYMPTOMS = [
    "nausea",
    "dizziness",
    "palpitations",
    "indigestion",
    "atypical_pain",
]


def _is_yes(values, code):
    return values.get(code) == YES


def _is_unknown(values, code):
    return values.get(code) == UNKNOWN


def _count_yes(values, codes):
    return sum(1 for code in codes if _is_yes(values, code))


def _duration_minutes(extra_data):
    raw_value = extra_data.get("chest_pain_duration_minutes")
    if raw_value in (None, ""):
        return 0
    try:
        return max(0, int(raw_value))
    except (TypeError, ValueError):
        return 0


def _calculate_score(symptoms, risk_factors, extra_data):
    score = 0
    for code, weight in SYMPTOM_WEIGHTS.items():
        if code == "pain_duration_10":
            continue
        if _is_yes(symptoms, code):
            score += weight
        elif weight >= CRITICAL_WEIGHT_THRESHOLD and _is_unknown(symptoms, code):
            score += weight // 2

    if _duration_minutes(extra_data) >= 10:
        score += SYMPTOM_WEIGHTS["pain_duration_10"]

    for code, weight in RISK_FACTOR_WEIGHTS.items():
        if _is_yes(risk_factors, code):
            score += weight
        elif weight >= CRITICAL_WEIGHT_THRESHOLD and _is_unknown(risk_factors, code):
            score += weight // 2

    # Solo sumar advanced_age por edad si NO fue ya contado desde risk_factors
    if not _is_yes(risk_factors, "advanced_age"):
        age = extra_data.get("age")
        try:
            if age not in (None, "") and int(age) >= 65:
                score += RISK_FACTOR_WEIGHTS["advanced_age"]
        except (TypeError, ValueError):
            pass

    return score


def evaluate_iam(symptoms: dict, risk_factors: dict, extra_data: dict) -> dict:
    symptoms = symptoms or {}
    risk_factors = risk_factors or {}
    extra_data = extra_data or {}

    score = _calculate_score(symptoms, risk_factors, extra_data)
    duration = _duration_minutes(extra_data)
    fired_rules = []
    critical_rule = False
    minimum_risk = "BAJO"

    chest_pain = _is_yes(symptoms, "chest_pain")
    shortness_breath = _is_yes(symptoms, "shortness_breath")
    syncope = _is_yes(symptoms, "syncope")

    rule_1_companion = any(
        _is_yes(symptoms, code)
        for code in ["radiation", "shortness_breath", "cold_sweat", "nausea", "vomiting", "syncope"]
    )
    if chest_pain and duration >= 10 and rule_1_companion:
        critical_rule = True
        fired_rules.append(
            {
                "code": "R1",
                "name": "Emergencia clásica",
                "message": "Dolor u opresión en pecho por 10 minutos o más con síntomas acompañantes relevantes.",
            }
        )

    accompanying_count = _count_yes(symptoms, ACCOMPANYING_SYMPTOMS)
    if chest_pain and accompanying_count >= 2:
        critical_rule = True
        fired_rules.append(
            {
                "code": "R2",
                "name": "Dolor de pecho con síntomas acompañantes",
                "message": f"Dolor de pecho con {accompanying_count} síntomas acompañantes.",
            }
        )

    if syncope and (chest_pain or shortness_breath):
        critical_rule = True
        fired_rules.append(
            {
                "code": "R3",
                "name": "Síncope o dificultad respiratoria fuerte",
                "message": "Desmayo o síncope junto con dolor de pecho o falta de aire.",
            }
        )

    atypical_count = _count_yes(symptoms, ATYPICAL_SYMPTOMS)
    risk_factor_count = _count_yes(risk_factors, RISK_FACTOR_WEIGHTS.keys())
    # Solo sumar advanced_age por edad si NO fue ya contado desde risk_factors
    if not _is_yes(risk_factors, "advanced_age"):
        try:
            if extra_data.get("age") not in (None, "") and int(extra_data.get("age")) >= 65:
                risk_factor_count += 1
        except (TypeError, ValueError):
            pass

    if atypical_count >= 2 and risk_factor_count >= 2:
        minimum_risk = "MEDIO"
        fired_rules.append(
            {
                "code": "R4",
                "name": "Síntomas atípicos en persona con riesgo",
                "message": f"{atypical_count} síntomas atípicos y {risk_factor_count} factores de riesgo.",
            }
        )

    high_risk_factor = any(
        _is_yes(risk_factors, code)
        for code in ["diabetes", "hypertension", "previous_heart_attack"]
    )
    moderate_count = _count_yes(symptoms, MODERATE_SYMPTOMS)
    if high_risk_factor and moderate_count >= 2:
        minimum_risk = "MEDIO"
        fired_rules.append(
            {
                "code": "R5",
                "name": "Factores de riesgo altos con síntomas moderados",
                "message": f"Factor de riesgo importante con {moderate_count} síntomas moderados.",
            }
        )

    mild_count = _count_yes(symptoms, LEVE_SYMPTOMS)
    if not chest_pain and not shortness_breath and not syncope and mild_count <= 1:
        fired_rules.append(
            {
                "code": "R6",
                "name": "Bajo riesgo",
                "message": "No se reportan dolor de pecho, falta de aire ni síncope; hay pocos síntomas leves.",
            }
        )

    if critical_rule or score >= 60:
        risk_level = "ALTO"
    elif score >= 30 or minimum_risk == "MEDIO":
        risk_level = "MEDIO"
    else:
        risk_level = "BAJO"

    if risk_level == "ALTO":
        recommendation = (
            "POSIBLE EMERGENCIA: acuda a urgencias o llame al 911. "
            "No conduzca usted mismo. El sistema indica alta sospecha y requiere valoración urgente."
        )
    elif risk_level == "MEDIO":
        recommendation = (
            "Se recomienda valoración médica el mismo día o lo antes posible, especialmente si los síntomas continúan, "
            "aumentan o aparecen dolor de pecho, falta de aire, sudoración fría, vómito o desmayo."
        )
    else:
        recommendation = (
            "El riesgo estimado es bajo con los datos ingresados. Manténgase atento a cambios y solicite atención "
            "médica si los síntomas persisten, aumentan o se presentan signos de alarma."
        )

    if fired_rules:
        explanation = "Reglas activadas: " + " ".join(
            f"{rule['code']} - {rule['message']}" for rule in fired_rules
        )
    else:
        explanation = "No se activaron reglas específicas de alarma; el nivel se estimó por puntuación."

    return {
        "risk_level": risk_level,
        "score": score,
        "recommendation": recommendation,
        "explanation": explanation,
        "fired_rules": fired_rules,
    }
