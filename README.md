# Sistema Experto Experimental para Preevaluacion de IAM

Aplicacion web experimental de triaje para detectar posible riesgo temprano de Infarto Agudo al Miocardio (IAM). Usa reglas if-then, puntuacion ponderada y persistencia en PostgreSQL local.

Este sistema no diagnostica. Solo orienta una recomendacion basica segun sintomas y factores de riesgo ingresados.

## Requisitos

- Python 3.11 o superior.
- PostgreSQL local.
- Git.
- Windows con terminal PowerShell o CMD.

## Stack

- Flask.
- Flask-SQLAlchemy.
- Flask-Migrate.
- PostgreSQL con `psycopg2-binary`.
- Jinja2, HTML, CSS y JavaScript simple.
- pytest.

## Instalacion en Windows

1. Clonar el repositorio y entrar al proyecto:

```powershell
git clone <URL_DEL_REPOSITORIO>
cd sistema_experto_iam
```

2. Crear y activar entorno virtual:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\activate
```

3. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

## Configuracion de PostgreSQL local

Puede crear la base con `psql` o pgAdmin.

Con `psql`, ejecute como usuario administrador de PostgreSQL:

```sql
CREATE USER experto_user WITH PASSWORD 'experto_pass';
CREATE DATABASE sistema_experto_iam OWNER experto_user;
GRANT ALL PRIVILEGES ON DATABASE sistema_experto_iam TO experto_user;
```

Tambien puede usar el archivo:

```powershell
psql -U postgres -f sql/init_database.sql
```

El repositorio incluye scripts SQL para la entrega:

- `sql/init_database.sql`: crea el usuario y la base de datos local de desarrollo.
- `sql/schema.sql`: contiene la estructura de tablas, llaves, indices y secuencias.
- `sql/seed_catalog.sql`: contiene solo datos semilla de catalogos medicos, sin evaluaciones de pacientes.
- `sql/database_schema_and_seed.sql`: script completo con estructura y datos semilla. Es el archivo recomendado si se necesita recrear la base del proyecto desde cero despues de crear la base vacia.

Para aplicar el script completo en una base ya creada:

```powershell
psql -U experto_user -d sistema_experto_iam -f sql/database_schema_and_seed.sql
```

## Variables de entorno

Crear un archivo `.env` basado en `.env.example`:

```env
DATABASE_URL=postgresql+psycopg2://experto_user:experto_pass@localhost:5432/sistema_experto_iam
SECRET_KEY=dev_secret_key_change_me
FLASK_ENV=development
```

Cambie `SECRET_KEY` para un ambiente real.

## Inicializar base de datos

Con el entorno virtual activado:

```powershell
flask --app run.py db init
flask --app run.py db migrate -m "initial migration"
flask --app run.py db upgrade
python -m app.seed_data
```

Nota: la carpeta `migrations/` se incluye vacia para el flujo de Flask-Migrate. Si ya existe una carpeta de migraciones generada, no vuelva a ejecutar `db init`.

## Ejecutar la aplicacion

```powershell
python run.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

## Ejecutar pruebas

```powershell
pytest
```

## Rutas web

- `GET /`: inicio y aviso medico.
- `GET /evaluacion`: formulario de sintomas y factores de riesgo.
- `POST /evaluacion`: procesa y guarda evaluacion.
- `GET /resultado/<id>`: muestra resultado.
- `GET /historial`: lista evaluaciones previas.

## API JSON

### Crear evaluacion

`POST /api/evaluations`

Ejemplo:

```json
{
  "symptoms": {
    "chest_pain": "yes",
    "radiation": "yes",
    "cold_sweat": "yes"
  },
  "risk_factors": {
    "hypertension": "yes"
  },
  "extra_data": {
    "patient_alias": "Paciente 1",
    "age": 68,
    "sex": "mujer",
    "chest_pain_duration_minutes": 15
  }
}
```

Valores aceptados para sintomas y factores: `yes`, `no`, `unknown`.

### Consultar evaluacion

- `GET /api/evaluations/<id>`

### Catalogos

- `GET /api/symptoms`
- `GET /api/risk-factors`

## Reglas principales

- Riesgo ALTO si hay dolor de pecho por 10 minutos o mas y sintomas acompanantes relevantes.
- Riesgo ALTO si hay dolor de pecho con dos o mas sintomas acompanantes.
- Riesgo ALTO si hay sincope con dolor de pecho o falta de aire.
- Riesgo MEDIO o ALTO si hay sintomas atipicos junto con varios factores de riesgo.
- Riesgo minimo MEDIO si hay diabetes, hipertension o antecedente de infarto con sintomas moderados.
- Riesgo BAJO si no hay dolor de pecho, falta de aire ni sincope y hay pocos sintomas leves.

## Aviso medico

Este sistema es experimental y no sustituye la valoracion de un medico. Ante dolor intenso en el pecho, falta de aire, sudoracion fria, nausea, vomito, desmayo o sintomas graves, acuda a urgencias o llame al 911.

El sistema no recomienda medicamentos y no debe afirmar que una persona tiene infarto. Debe interpretarse como apoyo de preevaluacion.

## Solucion de errores comunes

### PostgreSQL no esta iniciado

Abra la aplicacion Servicios de Windows y confirme que el servicio de PostgreSQL este en ejecucion.

### Contrasena incorrecta

Revise que la contrasena del usuario coincida con la URL:

```env
postgresql+psycopg2://experto_user:experto_pass@localhost:5432/sistema_experto_iam
```

### `psycopg2` no instala

Este proyecto usa `psycopg2-binary`. Actualice pip e intente de nuevo:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### `DATABASE_URL` mal escrita

Confirme que use el prefijo:

```text
postgresql+psycopg2://
```

### Puerto 5432 ocupado

Revise si otra instancia de PostgreSQL usa el puerto. Puede cambiar el puerto en PostgreSQL y actualizar `.env`.

### Puerto 5000 ocupado

Ejecute Flask en otro puerto:

```powershell
flask --app run.py run --port 5001
```
