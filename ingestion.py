
import mysql.connector
import psycopg2
import pandas as pd

from pathlib import Path
from getpass import getpass


# Emplacement du fichier CSV
DOSSIER = Path(__file__).parent
FICHIER_CSV = DOSSIER / "fournisseur.xlsx.csv"


def lire_mysql():
    print("\n--- Lecture de MySQL ---")

    connexion = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password=mot_de_passe_mysql,
        database="pipeline_mysql"
    )

    curseur = connexion.cursor()

    curseur.execute("""
        SELECT id_frs, libelle_frs, adresse_frs,
               cat_frs, date_naissance, genre
        FROM fournisseur
    """)

    donnees = curseur.fetchall()

    curseur.close()
    connexion.close()

    print(f"{len(donnees)} fournisseurs récupérés depuis MySQL.")

    return donnees


def lire_postgresql():
    print("\n--- Lecture de PostgreSQL ---")

    connexion = psycopg2.connect(
        host="localhost",
        port=5432,
        database="pipeline_postgres",
        user="pipeline_user",
        password=mot_de_passe_postgres
    )

    curseur = connexion.cursor()

    curseur.execute("""
        SELECT id, nom, prenom, societe,
               date_naissance, lieu_naissance, adresse
        FROM personne
    """)

    donnees = curseur.fetchall()

    curseur.close()
    connexion.close()

    print(f"{len(donnees)} personnes récupérées depuis PostgreSQL.")

    return donnees


def lire_csv():
    print("\n--- Lecture du fichier CSV ---")

    df = pd.read_csv(
        FICHIER_CSV,
        dtype=str,
        keep_default_na=False
    )

    donnees = list(df.itertuples(index=False, name=None))

    print(f"{len(donnees)} fournisseurs récupérés depuis le CSV.")

    return donnees


def inserer_donnees(mysql_data, postgres_data, csv_data):
    print("\n--- Insertion dans la base centrale ---")

    connexion = psycopg2.connect(
        host="localhost",
        port=5432,
        database="pipeline_warehouse",
        user="pipeline_user",
        password=mot_de_passe_postgres
    )

    try:
        curseur = connexion.cursor()

        # Rechargement complet des tables RAW
        curseur.execute("""
            TRUNCATE TABLE
                raw.fournisseur_mysql,
                raw.personne_postgres,
                raw.fournisseur_excel
        """)

        # Insertion des données MySQL
        curseur.executemany("""
            INSERT INTO raw.fournisseur_mysql
            (id_frs, libelle_frs, adresse_frs,
             cat_frs, date_naissance, genre)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, mysql_data)

        # Insertion des données PostgreSQL
        curseur.executemany("""
            INSERT INTO raw.personne_postgres
            (id, nom, prenom, societe,
             date_naissance, lieu_naissance, adresse)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, postgres_data)

        # Insertion des données CSV
        curseur.executemany("""
            INSERT INTO raw.fournisseur_excel
            (nif, stat, cin, libelle, tel)
            VALUES (%s, %s, %s, %s, %s)
        """, csv_data)

        connexion.commit()

        print("\nIngestion terminée avec succès !")
        print(f"MySQL : {len(mysql_data)} lignes insérées.")
        print(f"PostgreSQL : {len(postgres_data)} lignes insérées.")
        print(f"CSV : {len(csv_data)} lignes insérées.")

        curseur.close()

    except Exception:
        connexion.rollback()
        print("\nErreur pendant l'insertion. Annulation des modifications.")
        raise

    finally:
        connexion.close()


# Programme principal
if __name__ == "__main__":

    mot_de_passe_mysql = getpass("Mot de passe MySQL (Entrée si aucun) : ")
    mot_de_passe_postgres = getpass("Mot de passe PostgreSQL : ")

    donnees_mysql = lire_mysql()
    donnees_postgres = lire_postgresql()
    donnees_csv = lire_csv()

    inserer_donnees(
        donnees_mysql,
        donnees_postgres,
        donnees_csv
    )
