
import psycopg2
import unicodedata
import re
from getpass import getpass


def normaliser_nom(nom):
    """Mettre un nom en majuscules et supprimer les caractères inutiles."""

    if not nom:
        return ""

    nom = unicodedata.normalize("NFD", nom)
    nom = "".join(
        caractere for caractere in nom
        if unicodedata.category(caractere) != "Mn"
    )

    nom = nom.upper()
    nom = re.sub(r"[^A-Z0-9]", "", nom)

    return nom


def lire_donnees(connexion):
    curseur = connexion.cursor()

    # Lecture des données MySQL déjà copiées dans RAW
    curseur.execute("""
        SELECT id_frs, libelle_frs, adresse_frs,
               cat_frs, date_naissance, genre
        FROM raw.fournisseur_mysql
    """)
    donnees_mysql = curseur.fetchall()

    # Lecture des données PostgreSQL
    curseur.execute("""
        SELECT id, nom, prenom, societe,
               date_naissance, lieu_naissance, adresse
        FROM raw.personne_postgres
    """)
    donnees_postgres = curseur.fetchall()

    # Lecture des données CSV
    curseur.execute("""
        SELECT nif, stat, cin, libelle, tel
        FROM raw.fournisseur_excel
    """)
    donnees_csv = curseur.fetchall()

    curseur.close()

    return donnees_mysql, donnees_postgres, donnees_csv


def preparer_donnees(donnees_mysql, donnees_postgres, donnees_csv):

    fournisseurs = []

    # 1. Traitement des données MySQL
    for ligne in donnees_mysql:

        id_frs, libelle, adresse, categorie, date_naissance, genre = ligne

        est_societe = bool(categorie and categorie.strip())

        if est_societe:
            type_frns = 1
            nom = None
            prenom = None
            societe = libelle
            nom_identite = libelle
        else:
            type_frns = 0
            nom = libelle
            prenom = None
            societe = None
            nom_identite = libelle

        fournisseurs.append((
            type_frns,
            "MYSQL",
            str(id_frs),
            normaliser_nom(nom_identite),
            nom,
            prenom,
            societe,
            adresse,
            categorie,
            date_naissance,
            None,
            genre,
            None,
            None,
            None,
            None
        ))

    # 2. Traitement des données PostgreSQL
    for ligne in donnees_postgres:

        id_source, nom, prenom, societe, date_naissance, lieu, adresse = ligne

        est_societe = bool(societe and societe.strip())

        if est_societe:
            type_frns = 1
            nom_normalise = normaliser_nom(societe)
        else:
            type_frns = 0
            nom_normalise = normaliser_nom(
                (nom or "") + (prenom or "")
            )

        fournisseurs.append((
            type_frns,
            "POSTGRESQL",
            str(id_source),
            nom_normalise,
            nom,
            prenom,
            societe if est_societe else None,
            adresse,
            None,
            date_naissance,
            lieu,
            None,
            None,
            None,
            None,
            None
        ))

    # 3. Traitement des données CSV
    for ligne in donnees_csv:

        nif, stat, cin, libelle, tel = ligne

        est_societe = bool(
            nif and nif.strip() and stat and stat.strip()
        )

        if est_societe:
            type_frns = 1
            nom = None
            prenom = None
            societe = libelle
        else:
            type_frns = 0
            nom = libelle
            prenom = None
            societe = None

        fournisseurs.append((
            type_frns,
            "CSV",
            str(nif) if nif else str(cin),
            normaliser_nom(libelle),
            nom,
            prenom,
            societe,
            None,
            None,
            None,
            None,
            None,
            nif,
            stat,
            cin,
            tel
        ))

    return fournisseurs


def enregistrer_donnees(connexion, fournisseurs):

    curseur = connexion.cursor()

    # Rechargement complet de la table finale
    curseur.execute("""
        TRUNCATE TABLE public.fournisseur
    """)

    curseur.executemany("""
        INSERT INTO public.fournisseur (
            type_frns,
            source,
            id_source,
            nom_normalise,
            nom,
            prenom,
            societe,
            adresse,
            categorie,
            date_naissance,
            lieu_naissance,
            genre,
            nif,
            stat,
            cin,
            tel
        )
        VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s, %s, %s, %s
        )
    """, fournisseurs)

    connexion.commit()
    curseur.close()

    print("\nNormalisation terminée avec succès !")
    print(f"{len(fournisseurs)} fournisseurs enregistrés.")


if __name__ == "__main__":

    mot_de_passe = getpass("Mot de passe PostgreSQL : ")

    connexion = None

    try:
        connexion = psycopg2.connect(
            host="localhost",
            port=5432,
            database="pipeline_warehouse",
            user="pipeline_user",
            password=mot_de_passe
        )

        print("Connexion à la base centrale réussie.")

        mysql, postgres, csv = lire_donnees(connexion)

        print(f"MySQL : {len(mysql)} lignes lues.")
        print(f"PostgreSQL : {len(postgres)} lignes lues.")
        print(f"CSV : {len(csv)} lignes lues.")

        fournisseurs = preparer_donnees(mysql, postgres, csv)

        enregistrer_donnees(connexion, fournisseurs)

    except Exception as erreur:

        if connexion:
            connexion.rollback()

        print("\nErreur :", erreur)

    finally:
        if connexion:
            connexion.close()