-- Active: 1798391989276@@127.0.0.1@5432@pipeline_warehouse
CREATE DATABASE pipeline_mysql;

USE pipeline_mysql;

CREATE TABLE fournisseur (
    id_frs INT AUTO_INCREMENT PRIMARY KEY,
    libelle_frs VARCHAR(150),
    adresse_frs VARCHAR(150),
    cat_frs VARCHAR(20),
    date_naissance DATE,
    genre VARCHAR(10)
);

INSERT INTO fournisseur
(libelle_frs, adresse_frs, cat_frs, date_naissance, genre)
VALUES
('HAZOVATO SARL', 'Analamahitsy', 'SARL', '1985-04-12', 'F'),
('Mada Tech SARLU', 'Ankorondrano', 'SARLU', '1990-08-20', 'M'),
('SOA CONSTRUCTION SA', 'Ambohibao', 'SA', '1978-02-15', 'M'),
('VITA DISTRIBUTION SARL', 'Ivandry', 'SARL', '1988-11-03', 'F'),
('TANA SERVICES SARLU', 'Antanimena', 'SARLU', '1995-06-25', 'M'),
('HAZOVATO', 'Analamahitsy', 'SARL', '1985-04-12', 'F');

CREATE DATABASE pipeline_postgres;
\c pipeline_postgres;

CREATE TABLE personne (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100),
    prenom VARCHAR(100),
    societe VARCHAR(150),
    date_naissance DATE,
    lieu_naissance VARCHAR(100),
    adresse VARCHAR(150)
);

INSERT INTO personne
(nom, prenom, societe, date_naissance, lieu_naissance, adresse)
VALUES
('Razafindrakoto', 'Mialy', 'Hazovato',
 '1985-04-12', 'Antananarivo', 'Analamahitsy'),

('Rakoto', 'Jean', 'MADA TECH',
 '1990-08-20', 'Toamasina', 'Ankorondrano'),

('Andrianina', 'Hery', 'Soa Construction',
 '1978-02-15', 'Antsirabe', 'Ambohibao'),

('Rasoanaivo', 'Fara', 'Vita Distribution',
 '1988-11-03', 'Antananarivo', 'Ivandry'),

('Randria', 'Tovo', 'Tana Services',
 '1995-06-25', 'Fianarantsoa', 'Antanimena'),

('Razafindrakoto', 'Mialy', 'HAZOVATO',
 '1985-04-12', 'Antananarivo', 'Analamahitsy');

 --ingestion
 --sudo -u postgres psql -p 5432
 CREATE DATABASE pipeline_warehouse;

 CREATE SCHEMA raw;

CREATE TABLE raw.fournisseur_mysql (
    id_frs INT,
    libelle_frs VARCHAR(150),
    adresse_frs VARCHAR(150),
    cat_frs VARCHAR(20),
    date_naissance DATE,
    genre VARCHAR(10)
);

CREATE TABLE raw.personne_postgres (
    id INT,
    nom VARCHAR(100),
    prenom VARCHAR(100),
    societe VARCHAR(150),
    date_naissance DATE,
    lieu_naissance VARCHAR(100),
    adresse VARCHAR(150)
);

CREATE TABLE raw.fournisseur_excel (
    nif VARCHAR(30),
    stat VARCHAR(30),
    cin VARCHAR(30),
    libelle VARCHAR(150),
    tel VARCHAR(30)
);

CREATE TABLE public.typefournisseur (
    type_frns INT PRIMARY KEY,
    libelle VARCHAR(50) NOT NULL
);

INSERT INTO public.typefournisseur
(type_frns, libelle)
VALUES
(0, 'PERSONNE PHYSIQUE'),
(1, 'SOCIETE');

CREATE TABLE public.fournisseur (
    id SERIAL PRIMARY KEY,

    type_frns INT REFERENCES public.typefournisseur(type_frns),

    source VARCHAR(20) NOT NULL,
    id_source VARCHAR(50),

    nom_normalise VARCHAR(250),

    nom VARCHAR(150),
    prenom VARCHAR(150),
    societe VARCHAR(150),

    adresse VARCHAR(150),
    categorie VARCHAR(20),

    date_naissance DATE,
    lieu_naissance VARCHAR(100),
    genre VARCHAR(10),

    nif VARCHAR(30),
    stat VARCHAR(30),
    cin VARCHAR(30),
    tel VARCHAR(30)
);

CREATE ROLE pipeline_user LOGIN;

\password pipeline_user
-- mdp: pipeline_user

GRANT CONNECT ON DATABASE pipeline_postgres TO pipeline_user;
GRANT CONNECT ON DATABASE pipeline_warehouse TO pipeline_user;

\c pipeline_postgres

GRANT USAGE ON SCHEMA public TO pipeline_user;
GRANT SELECT ON TABLE public.personne TO pipeline_user;

\c pipeline_warehouse

GRANT USAGE ON SCHEMA raw TO pipeline_user;

GRANT SELECT, INSERT, TRUNCATE
ON raw.fournisseur_mysql,
   raw.personne_postgres,
   raw.fournisseur_excel
TO pipeline_user;

GRANT SELECT, INSERT, TRUNCATE
ON public.fournisseur
TO pipeline_user;

GRANT USAGE, SELECT
ON SEQUENCE public.fournisseur_id_seq
TO pipeline_user;