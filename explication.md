
# Comment fonctionne le pipeline avec ces trois sources ?
Maintenant, imaginons que nous développons notre pipeline.

Il comporte plusieurs étapes.

## 1. Ingestion (Collecte)

   On récupère les données provenant de MySQL, PostgreSQL et Excel.

   À cette étape, on ne modifie pas encore les données. On les récupère telles qu'elles sont.

## 2. Stockage des données brutes (Raw Data)

   On conserve une copie des données originales.

   Exemple : HAZOVATO, Hazovato, HAZOVAT.

## 3. Nettoyage (Data Cleaning)

   On corrige les problèmes de format :

- Mettre les noms dans un format uniforme.
- Supprimer les espaces inutiles.
- Uniformiser les numéros de téléphone.
- Détecter les valeurs manquantes.

## 4. Transformation (Transformation)

   On transforme les données pour leur donner une structure commune.

   Exemple :

   MADA TECH SARLU → MADA TECH

   On peut également créer une colonne nom_normalise.

## 5. Déduplication et rapprochement (Matching)

   On cherche à savoir si deux enregistrements représentent la même entreprise.

   Par exemple :

- HAZOVATO SARL
- Hazovato
- HAZOVAT
  On compare plusieurs informations : NIF, adresse, nom, téléphone et éventuellement les informations du représentant.

## 6. Stockage final (Data Warehouse)

   On enregistre les données consolidées dans une base centralisée.

   Chaque fournisseur possède un identifiant unique et ses informations sont regroupées.

## 7. Exploitation des données

   Un Data Analyst utilise Power BI pour créer des tableaux de bord, statistiques et rapports.


# **Les notions importantes à retenir de ton cours**

| Notion           | Rôle                                                                |
| ---------------- | -------------------------------------------------------------------- |
| Data Engineer    | Construit et maintient les pipelines de données.                    |
| Data Analyst     | Analyse les données et crée des rapports.                          |
| Big Data         | Traite des volumes de données très importants.                     |
| Data Warehouse   | Stocke les données consolidées pour l'analyse.                     |
| Power BI         | Permet de créer des tableaux de bord et des rapports.               |
| Machine Learning | Permet notamment de faire des classifications et des prédictions.   |
| MapReduce        | Permet de répartir le traitement de grandes quantités de données. |


Source 1
MySQL — Fournisseurs
id_frs, libelle_frs, adresse_frs, cat_frs...

Source 2
PostgreSQL — Personnes et sociétés
nom, prenom, societe, date_naissance...

Source 3
Excel — Informations administratives
nif, stat, cin, libelle, tel...

DATA PIPELINE
Collecte → Nettoyage → Transformation → Fusion → Stockage

Base de données centralisée
Données propres, normalisées et sans doublons

Utilisateur final
Data Analyst, tableaux de bord Power BI, statistiques...
