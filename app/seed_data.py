from app import create_app #crea la aplicación en flask
from app.extensions import db  #para conectarse a la base de datos
from app.models import Disease, RiskFactor, Symptom   #modelo de las tablas de la base de datos de interes

#variable de disclaimer o aviso legal
DISCLAIMER = (
    "Este sistema es experimental y no sustituye la valoración de un médico. "
    "Ante dolor intenso en el pecho, falta de aire, sudoración fría, náusea, vómito, "
    "desmayo o síntomas graves, acuda a urgencias o llame al 911."
)
#lista de sintomas que se guardará en la base de datos
SYMPTOMS = [
    ("chest_pain", "Dolor u opresión en el pecho", "Dolor, presión o molestia en el pecho.", "principal", 30, True),
    ("pressure_retrosternal", "Peso o presión en el centro del pecho", "Sensación de peso detrás del esternón.", "principal", 15, True),
    ("radiation", "Dolor que se corre a otra zona", "Dolor hacia brazo, cuello, mandíbula, espalda, hombro o estómago.", "principal", 20, True),
    ("shortness_breath", "Falta de aire", "Sensación de no poder respirar bien.", "principal", 20, True),
    ("cold_sweat", "Sudoración fría o abundante", "Sudor frío o sudoración mayor a la habitual.", "principal", 15, True),
    ("nausea", "Náusea", "Ganas de vomitar.", "principal", 10, False),
    ("vomiting", "Vómito", "Ha vomitado durante el episodio actual.", "principal", 10, False),
    ("dizziness", "Mareo", "Sensación de inestabilidad o debilidad.", "principal", 10, False),
    ("syncope", "Desmayo o síncope", "Pérdida de conocimiento o sensación de desmayo.", "principal", 25, True),
    ("palpitations", "Palpitaciones", "Latidos rápidos, fuertes o irregulares.", "principal", 10, False),
    ("extreme_fatigue", "Fatiga extrema", "Cansancio muy intenso o inusual.", "principal", 10, False),
    ("pallor", "Palidez", "Piel pálida o aspecto muy decaído.", "principal", 8, False),
    ("respiratory_distress", "Dificultad respiratoria", "Dificultad marcada para respirar.", "principal", 20, True),
    ("epigastric_pain", "Dolor en la boca del estómago", "Dolor o ardor en epigastrio.", "atipico", 10, False),
    ("indigestion", "Indigestión no relacionada con alimentos", "Molestia digestiva sin relación clara con comida.", "atipico", 10, False),
    ("atypical_pain", "Malestar punzante o no clásico", "Dolor o malestar poco habitual.", "atipico", 8, False),
    ("back_jaw_shoulder_pain", "Dolor de espalda, mandíbula u hombro", "Molestia en espalda, mandíbula u hombro.", "atipico", 10, False),
]
#lista de factores de riesgo
RISK_FACTORS = [
    ("advanced_age", "Edad avanzada", "Mayor riesgo por edad, especialmente desde 65 años.", 8),
    ("hypertension", "Hipertensión", "Presión arterial alta diagnosticada.", 10),
    ("diabetes", "Diabetes", "Diabetes diagnosticada.", 10),
    ("smoking", "Tabaquismo", "Fuma actualmente o fumó de forma importante.", 8),
    ("high_cholesterol", "Colesterol alto", "Colesterol o triglicéridos elevados.", 8),
    ("obesity", "Obesidad", "Peso por encima de lo recomendado para su talla.", 6),
    ("previous_cardiovascular_disease", "Enfermedad cardiovascular previa", "Antecedente de enfermedad del corazón o circulación.", 15),
    ("previous_heart_attack", "Antecedente de infarto", "Ha tenido un infarto previamente.", 20),
    ("family_history", "Antecedente familiar cardiovascular", "Familiares cercanos con enfermedad cardiovascular.", 8),
    ("sedentary_lifestyle", "Sedentarismo", "Realiza poca actividad física.", 6),
]

#esta función nos permite crear en la base de datos las tablas necesarias en caso de que no exista
def seed():
    db.create_all()

    if not Disease.query.filter_by(name="Infarto Agudo al Miocardio").first(): #esto nos permite evaluar las enfermedades en caso de que no exista, si no se agrega en la bd
        db.session.add(
            Disease(
                name="Infarto Agudo al Miocardio",
                description=(
                    "Preevaluación experimental de signos tempranos relacionados con posible Infarto Agudo al Miocardio."
                ),
                medical_disclaimer=DISCLAIMER,
            )
        )

    for code, name, description, category, weight, is_red_flag in SYMPTOMS:
        symptom = Symptom.query.filter_by(code=code).first()
        if not symptom:
            db.session.add(
                Symptom(
                    code=code,
                    name=name,
                    description=description,
                    category=category,
                    weight=weight,
                    is_red_flag=is_red_flag,
                )
            )
#nos permite recorrer las listas de sintomas, en caso de que no exista un sintoma recien agregada en la bd esta se agrega sin crear duplicidad
    for code, name, description, weight in RISK_FACTORS:
        factor = RiskFactor.query.filter_by(code=code).first()
        if not factor:
            db.session.add(
                RiskFactor(
                    code=code,
                    name=name,
                    description=description,
                    weight=weight,
                )
            )
#Lo mismo que los sintomas, en caso de que un factor de riesgo se agregue, esta se registrará en la base de datos sin duplicamienot, asi actualizariamos la base de conocimientos
    db.session.commit()
#guardamos los cambios con este commmit

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        seed()
        print("Datos semilla cargados correctamente.")
