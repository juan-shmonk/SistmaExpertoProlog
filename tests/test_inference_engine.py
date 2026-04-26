from app.inference_engine import evaluate_iam


def test_classic_chest_pain_emergency_is_high():
    result = evaluate_iam(
        {
            "chest_pain": "yes",
            "radiation": "yes",
            "cold_sweat": "yes",
        },
        {},
        {"chest_pain_duration_minutes": 15},
    )

    assert result["risk_level"] == "ALTO"
    assert any(rule["code"] == "R1" for rule in result["fired_rules"])


def test_fatigue_nausea_diabetes_hypertension_is_medium():
    result = evaluate_iam(
        {
            "extreme_fatigue": "yes",
            "nausea": "yes",
        },
        {
            "diabetes": "yes",
            "hypertension": "yes",
        },
        {},
    )

    assert result["risk_level"] == "MEDIO"
    assert any(rule["code"] == "R5" for rule in result["fired_rules"])


def test_isolated_mild_symptom_without_risk_is_low():
    result = evaluate_iam(
        {
            "indigestion": "yes",
        },
        {},
        {},
    )

    assert result["risk_level"] == "BAJO"
    assert any(rule["code"] == "R6" for rule in result["fired_rules"])


def test_syncope_and_shortness_of_breath_is_high():
    result = evaluate_iam(
        {
            "syncope": "yes",
            "shortness_breath": "yes",
        },
        {},
        {},
    )

    assert result["risk_level"] == "ALTO"
    assert any(rule["code"] == "R3" for rule in result["fired_rules"])


def test_atypical_symptoms_with_multiple_risk_factors_is_medium_or_high():
    result = evaluate_iam(
        {
            "epigastric_pain": "yes",
            "indigestion": "yes",
            "back_jaw_shoulder_pain": "yes",
        },
        {
            "smoking": "yes",
            "high_cholesterol": "yes",
            "obesity": "yes",
        },
        {},
    )

    assert result["risk_level"] in {"MEDIO", "ALTO"}
    assert any(rule["code"] == "R4" for rule in result["fired_rules"])
