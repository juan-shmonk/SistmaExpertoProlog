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

