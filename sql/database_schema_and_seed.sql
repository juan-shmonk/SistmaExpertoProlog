-- Sistema Experto IAM - estructura y datos semilla
-- Generado sin datos de evaluaciones de pacientes.
-- Uso sugerido: psql -U experto_user -d sistema_experto_iam -f sql/database_schema_and_seed.sql

--
-- PostgreSQL database dump
--

\restrict SjlYuychiuyec20OLfNIWIfcmpxTvLoC53SaVmyeibJaZrRAkVqSYdlCqv4fPtT

-- Dumped from database version 18.3
-- Dumped by pg_dump version 18.3

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: public; Type: SCHEMA; Schema: -; Owner: -
--

-- *not* creating schema, since initdb creates it


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


--
-- Name: diseases; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.diseases (
    id integer NOT NULL,
    name character varying(160) NOT NULL,
    description text NOT NULL,
    medical_disclaimer text NOT NULL,
    created_at timestamp without time zone NOT NULL
);


--
-- Name: diseases_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.diseases_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: diseases_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.diseases_id_seq OWNED BY public.diseases.id;


--
-- Name: evaluation_risk_factors; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.evaluation_risk_factors (
    id integer NOT NULL,
    evaluation_id integer NOT NULL,
    risk_factor_id integer NOT NULL,
    answer character varying(20) NOT NULL
);


--
-- Name: evaluation_risk_factors_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.evaluation_risk_factors_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: evaluation_risk_factors_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.evaluation_risk_factors_id_seq OWNED BY public.evaluation_risk_factors.id;


--
-- Name: evaluation_symptoms; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.evaluation_symptoms (
    id integer NOT NULL,
    evaluation_id integer NOT NULL,
    symptom_id integer NOT NULL,
    answer character varying(20) NOT NULL,
    severity integer
);


--
-- Name: evaluation_symptoms_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.evaluation_symptoms_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: evaluation_symptoms_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.evaluation_symptoms_id_seq OWNED BY public.evaluation_symptoms.id;


--
-- Name: evaluations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.evaluations (
    id integer NOT NULL,
    patient_alias character varying(120),
    age integer,
    sex character varying(40),
    chest_pain_duration_minutes integer,
    risk_level character varying(20) NOT NULL,
    score integer NOT NULL,
    recommendation text NOT NULL,
    explanation text NOT NULL,
    fired_rules json NOT NULL,
    created_at timestamp without time zone NOT NULL
);


--
-- Name: evaluations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.evaluations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: evaluations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.evaluations_id_seq OWNED BY public.evaluations.id;


--
-- Name: risk_factors; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.risk_factors (
    id integer NOT NULL,
    code character varying(80) NOT NULL,
    name character varying(180) NOT NULL,
    description text NOT NULL,
    weight integer NOT NULL,
    created_at timestamp without time zone NOT NULL
);


--
-- Name: risk_factors_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.risk_factors_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: risk_factors_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.risk_factors_id_seq OWNED BY public.risk_factors.id;


--
-- Name: symptoms; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.symptoms (
    id integer NOT NULL,
    code character varying(80) NOT NULL,
    name character varying(180) NOT NULL,
    description text NOT NULL,
    category character varying(80) NOT NULL,
    weight integer NOT NULL,
    is_red_flag boolean NOT NULL,
    created_at timestamp without time zone NOT NULL
);


--
-- Name: symptoms_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.symptoms_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: symptoms_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.symptoms_id_seq OWNED BY public.symptoms.id;


--
-- Name: diseases id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.diseases ALTER COLUMN id SET DEFAULT nextval('public.diseases_id_seq'::regclass);


--
-- Name: evaluation_risk_factors id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_risk_factors ALTER COLUMN id SET DEFAULT nextval('public.evaluation_risk_factors_id_seq'::regclass);


--
-- Name: evaluation_symptoms id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_symptoms ALTER COLUMN id SET DEFAULT nextval('public.evaluation_symptoms_id_seq'::regclass);


--
-- Name: evaluations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluations ALTER COLUMN id SET DEFAULT nextval('public.evaluations_id_seq'::regclass);


--
-- Name: risk_factors id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.risk_factors ALTER COLUMN id SET DEFAULT nextval('public.risk_factors_id_seq'::regclass);


--
-- Name: symptoms id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.symptoms ALTER COLUMN id SET DEFAULT nextval('public.symptoms_id_seq'::regclass);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: diseases diseases_name_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.diseases
    ADD CONSTRAINT diseases_name_key UNIQUE (name);


--
-- Name: diseases diseases_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.diseases
    ADD CONSTRAINT diseases_pkey PRIMARY KEY (id);


--
-- Name: evaluation_risk_factors evaluation_risk_factors_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_risk_factors
    ADD CONSTRAINT evaluation_risk_factors_pkey PRIMARY KEY (id);


--
-- Name: evaluation_symptoms evaluation_symptoms_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_symptoms
    ADD CONSTRAINT evaluation_symptoms_pkey PRIMARY KEY (id);


--
-- Name: evaluations evaluations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluations
    ADD CONSTRAINT evaluations_pkey PRIMARY KEY (id);


--
-- Name: risk_factors risk_factors_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.risk_factors
    ADD CONSTRAINT risk_factors_pkey PRIMARY KEY (id);


--
-- Name: symptoms symptoms_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.symptoms
    ADD CONSTRAINT symptoms_pkey PRIMARY KEY (id);


--
-- Name: ix_evaluation_risk_factors_evaluation_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_evaluation_risk_factors_evaluation_id ON public.evaluation_risk_factors USING btree (evaluation_id);


--
-- Name: ix_evaluation_symptoms_evaluation_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_evaluation_symptoms_evaluation_id ON public.evaluation_symptoms USING btree (evaluation_id);


--
-- Name: ix_risk_factors_code; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX ix_risk_factors_code ON public.risk_factors USING btree (code);


--
-- Name: ix_symptoms_code; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX ix_symptoms_code ON public.symptoms USING btree (code);


--
-- Name: evaluation_risk_factors evaluation_risk_factors_evaluation_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_risk_factors
    ADD CONSTRAINT evaluation_risk_factors_evaluation_id_fkey FOREIGN KEY (evaluation_id) REFERENCES public.evaluations(id);


--
-- Name: evaluation_risk_factors evaluation_risk_factors_risk_factor_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_risk_factors
    ADD CONSTRAINT evaluation_risk_factors_risk_factor_id_fkey FOREIGN KEY (risk_factor_id) REFERENCES public.risk_factors(id);


--
-- Name: evaluation_symptoms evaluation_symptoms_evaluation_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_symptoms
    ADD CONSTRAINT evaluation_symptoms_evaluation_id_fkey FOREIGN KEY (evaluation_id) REFERENCES public.evaluations(id);


--
-- Name: evaluation_symptoms evaluation_symptoms_symptom_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.evaluation_symptoms
    ADD CONSTRAINT evaluation_symptoms_symptom_id_fkey FOREIGN KEY (symptom_id) REFERENCES public.symptoms(id);


--
-- PostgreSQL database dump complete
--

\unrestrict SjlYuychiuyec20OLfNIWIfcmpxTvLoC53SaVmyeibJaZrRAkVqSYdlCqv4fPtT


-- Datos semilla de catalogos

--
-- PostgreSQL database dump
--

\restrict FSTcsJOumBIgHFIIRHRnKfGKZ5AEn3hwpLnco06x5y8bG9NU9nNtj5n2xNslier

-- Dumped from database version 18.3
-- Dumped by pg_dump version 18.3

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: diseases; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.diseases (id, name, description, medical_disclaimer, created_at) VALUES (1, 'Infarto Agudo al Miocardio', 'PreevaluaciÃ³n experimental de signos tempranos relacionados con posible Infarto Agudo al Miocardio.', 'Este sistema es experimental y no sustituye la valoraciÃ³n de un mÃ©dico. Ante dolor intenso en el pecho, falta de aire, sudoraciÃ³n frÃ­a, nÃ¡usea, vÃ³mito, desmayo o sÃ­ntomas graves, acuda a urgencias o llame al 911.', '2026-04-26 20:25:48.270006');


--
-- Data for Name: risk_factors; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (1, 'advanced_age', 'Edad avanzada', 'Mayor riesgo por edad, especialmente desde 65 aÃ±os.', 8, '2026-04-26 20:25:48.324639');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (2, 'hypertension', 'HipertensiÃ³n', 'PresiÃ³n arterial alta diagnosticada.', 10, '2026-04-26 20:25:48.32853');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (3, 'diabetes', 'Diabetes', 'Diabetes diagnosticada.', 10, '2026-04-26 20:25:48.330953');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (4, 'smoking', 'Tabaquismo', 'Fuma actualmente o fumÃ³ de forma importante.', 8, '2026-04-26 20:25:48.334054');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (5, 'high_cholesterol', 'Colesterol alto', 'Colesterol o triglicÃ©ridos elevados.', 8, '2026-04-26 20:25:48.336604');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (6, 'obesity', 'Obesidad', 'Peso por encima de lo recomendado para su talla.', 6, '2026-04-26 20:25:48.33929');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (7, 'previous_cardiovascular_disease', 'Enfermedad cardiovascular previa', 'Antecedente de enfermedad del corazÃ³n o circulaciÃ³n.', 15, '2026-04-26 20:25:48.341354');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (8, 'previous_heart_attack', 'Antecedente de infarto', 'Ha tenido un infarto previamente.', 20, '2026-04-26 20:25:48.343306');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (9, 'family_history', 'Antecedente familiar cardiovascular', 'Familiares cercanos con enfermedad cardiovascular.', 8, '2026-04-26 20:25:48.345254');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (10, 'sedentary_lifestyle', 'Sedentarismo', 'Realiza poca actividad fÃ­sica.', 6, '2026-04-26 20:25:48.347429');


--
-- Data for Name: symptoms; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (1, 'chest_pain', 'Dolor u opresiÃ³n en el pecho', 'Dolor, presiÃ³n o molestia en el pecho.', 'principal', 30, true, '2026-04-26 20:25:48.278176');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (2, 'pressure_retrosternal', 'Peso o presiÃ³n en el centro del pecho', 'SensaciÃ³n de peso detrÃ¡s del esternÃ³n.', 'principal', 15, true, '2026-04-26 20:25:48.283414');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (3, 'radiation', 'Dolor que se corre a otra zona', 'Dolor hacia brazo, cuello, mandÃ­bula, espalda, hombro o estÃ³mago.', 'principal', 20, true, '2026-04-26 20:25:48.286315');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (4, 'shortness_breath', 'Falta de aire', 'SensaciÃ³n de no poder respirar bien.', 'principal', 20, true, '2026-04-26 20:25:48.288542');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (5, 'cold_sweat', 'SudoraciÃ³n frÃ­a o abundante', 'Sudor frÃ­o o sudoraciÃ³n mayor a la habitual.', 'principal', 15, true, '2026-04-26 20:25:48.290803');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (6, 'nausea', 'NÃ¡usea', 'Ganas de vomitar.', 'principal', 10, false, '2026-04-26 20:25:48.292873');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (7, 'vomiting', 'VÃ³mito', 'Ha vomitado durante el episodio actual.', 'principal', 10, false, '2026-04-26 20:25:48.294856');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (8, 'dizziness', 'Mareo', 'SensaciÃ³n de inestabilidad o debilidad.', 'principal', 10, false, '2026-04-26 20:25:48.296912');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (9, 'syncope', 'Desmayo o sÃ­ncope', 'PÃ©rdida de conocimiento o sensaciÃ³n de desmayo.', 'principal', 25, true, '2026-04-26 20:25:48.30037');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (10, 'palpitations', 'Palpitaciones', 'Latidos rÃ¡pidos, fuertes o irregulares.', 'principal', 10, false, '2026-04-26 20:25:48.302751');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (11, 'extreme_fatigue', 'Fatiga extrema', 'Cansancio muy intenso o inusual.', 'principal', 10, false, '2026-04-26 20:25:48.304769');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (12, 'pallor', 'Palidez', 'Piel pÃ¡lida o aspecto muy decaÃ­do.', 'principal', 8, false, '2026-04-26 20:25:48.307776');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (13, 'respiratory_distress', 'Dificultad respiratoria', 'Dificultad marcada para respirar.', 'principal', 20, true, '2026-04-26 20:25:48.310087');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (14, 'epigastric_pain', 'Dolor en la boca del estÃ³mago', 'Dolor o ardor en epigastrio.', 'atipico', 10, false, '2026-04-26 20:25:48.312103');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (15, 'indigestion', 'IndigestiÃ³n no relacionada con alimentos', 'Molestia digestiva sin relaciÃ³n clara con comida.', 'atipico', 10, false, '2026-04-26 20:25:48.314344');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (16, 'atypical_pain', 'Malestar punzante o no clÃ¡sico', 'Dolor o malestar poco habitual.', 'atipico', 8, false, '2026-04-26 20:25:48.317617');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (17, 'back_jaw_shoulder_pain', 'Dolor de espalda, mandÃ­bula u hombro', 'Molestia en espalda, mandÃ­bula u hombro.', 'atipico', 10, false, '2026-04-26 20:25:48.3202');


--
-- Name: diseases_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.diseases_id_seq', 1, true);


--
-- Name: risk_factors_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.risk_factors_id_seq', 10, true);


--
-- Name: symptoms_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.symptoms_id_seq', 17, true);


--
-- PostgreSQL database dump complete
--

\unrestrict FSTcsJOumBIgHFIIRHRnKfGKZ5AEn3hwpLnco06x5y8bG9NU9nNtj5n2xNslier

