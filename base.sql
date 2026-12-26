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