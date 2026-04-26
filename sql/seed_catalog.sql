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

INSERT INTO public.diseases (id, name, description, medical_disclaimer, created_at) VALUES (1, 'Infarto Agudo al Miocardio', 'Preevaluación experimental de signos tempranos relacionados con posible Infarto Agudo al Miocardio.', 'Este sistema es experimental y no sustituye la valoración de un médico. Ante dolor intenso en el pecho, falta de aire, sudoración fría, náusea, vómito, desmayo o síntomas graves, acuda a urgencias o llame al 911.', '2026-04-26 20:25:48.270006');


--
-- Data for Name: risk_factors; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (1, 'advanced_age', 'Edad avanzada', 'Mayor riesgo por edad, especialmente desde 65 años.', 8, '2026-04-26 20:25:48.324639');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (2, 'hypertension', 'Hipertensión', 'Presión arterial alta diagnosticada.', 10, '2026-04-26 20:25:48.32853');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (3, 'diabetes', 'Diabetes', 'Diabetes diagnosticada.', 10, '2026-04-26 20:25:48.330953');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (4, 'smoking', 'Tabaquismo', 'Fuma actualmente o fumó de forma importante.', 8, '2026-04-26 20:25:48.334054');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (5, 'high_cholesterol', 'Colesterol alto', 'Colesterol o triglicéridos elevados.', 8, '2026-04-26 20:25:48.336604');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (6, 'obesity', 'Obesidad', 'Peso por encima de lo recomendado para su talla.', 6, '2026-04-26 20:25:48.33929');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (7, 'previous_cardiovascular_disease', 'Enfermedad cardiovascular previa', 'Antecedente de enfermedad del corazón o circulación.', 15, '2026-04-26 20:25:48.341354');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (8, 'previous_heart_attack', 'Antecedente de infarto', 'Ha tenido un infarto previamente.', 20, '2026-04-26 20:25:48.343306');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (9, 'family_history', 'Antecedente familiar cardiovascular', 'Familiares cercanos con enfermedad cardiovascular.', 8, '2026-04-26 20:25:48.345254');
INSERT INTO public.risk_factors (id, code, name, description, weight, created_at) VALUES (10, 'sedentary_lifestyle', 'Sedentarismo', 'Realiza poca actividad física.', 6, '2026-04-26 20:25:48.347429');


--
-- Data for Name: symptoms; Type: TABLE DATA; Schema: public; Owner: -
--

INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (1, 'chest_pain', 'Dolor u opresión en el pecho', 'Dolor, presión o molestia en el pecho.', 'principal', 30, true, '2026-04-26 20:25:48.278176');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (2, 'pressure_retrosternal', 'Peso o presión en el centro del pecho', 'Sensación de peso detrás del esternón.', 'principal', 15, true, '2026-04-26 20:25:48.283414');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (3, 'radiation', 'Dolor que se corre a otra zona', 'Dolor hacia brazo, cuello, mandíbula, espalda, hombro o estómago.', 'principal', 20, true, '2026-04-26 20:25:48.286315');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (4, 'shortness_breath', 'Falta de aire', 'Sensación de no poder respirar bien.', 'principal', 20, true, '2026-04-26 20:25:48.288542');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (5, 'cold_sweat', 'Sudoración fría o abundante', 'Sudor frío o sudoración mayor a la habitual.', 'principal', 15, true, '2026-04-26 20:25:48.290803');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (6, 'nausea', 'Náusea', 'Ganas de vomitar.', 'principal', 10, false, '2026-04-26 20:25:48.292873');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (7, 'vomiting', 'Vómito', 'Ha vomitado durante el episodio actual.', 'principal', 10, false, '2026-04-26 20:25:48.294856');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (8, 'dizziness', 'Mareo', 'Sensación de inestabilidad o debilidad.', 'principal', 10, false, '2026-04-26 20:25:48.296912');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (9, 'syncope', 'Desmayo o síncope', 'Pérdida de conocimiento o sensación de desmayo.', 'principal', 25, true, '2026-04-26 20:25:48.30037');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (10, 'palpitations', 'Palpitaciones', 'Latidos rápidos, fuertes o irregulares.', 'principal', 10, false, '2026-04-26 20:25:48.302751');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (11, 'extreme_fatigue', 'Fatiga extrema', 'Cansancio muy intenso o inusual.', 'principal', 10, false, '2026-04-26 20:25:48.304769');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (12, 'pallor', 'Palidez', 'Piel pálida o aspecto muy decaído.', 'principal', 8, false, '2026-04-26 20:25:48.307776');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (13, 'respiratory_distress', 'Dificultad respiratoria', 'Dificultad marcada para respirar.', 'principal', 20, true, '2026-04-26 20:25:48.310087');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (14, 'epigastric_pain', 'Dolor en la boca del estómago', 'Dolor o ardor en epigastrio.', 'atipico', 10, false, '2026-04-26 20:25:48.312103');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (15, 'indigestion', 'Indigestión no relacionada con alimentos', 'Molestia digestiva sin relación clara con comida.', 'atipico', 10, false, '2026-04-26 20:25:48.314344');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (16, 'atypical_pain', 'Malestar punzante o no clásico', 'Dolor o malestar poco habitual.', 'atipico', 8, false, '2026-04-26 20:25:48.317617');
INSERT INTO public.symptoms (id, code, name, description, category, weight, is_red_flag, created_at) VALUES (17, 'back_jaw_shoulder_pain', 'Dolor de espalda, mandíbula u hombro', 'Molestia en espalda, mandíbula u hombro.', 'atipico', 10, false, '2026-04-26 20:25:48.3202');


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

