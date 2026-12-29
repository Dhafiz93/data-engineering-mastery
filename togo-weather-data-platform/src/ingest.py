
from pathlib import Path
import duckdb


def ingest_data():

    # 1. Determination des chemins
    project_dir = Path(__file__).resolve().parents[1]

    parquet_path = (
    project_dir / "data" / "raw"
    / "weather_observations_fictives.parquet"
    )

    csv_path = (
        project_dir / "data" / "reference"
        / "cities_reference.csv"
    )

    db_path = (
        project_dir / "databases"
        / "weather.duckdb"
    )

    # 2. Verification des fichiers sources
    if not parquet_path.is_file():
        raise FileNotFoundError(
            f"Fichier introuvable : {parquet_path}"
        )

    if not csv_path.is_file():
        raise FileNotFoundError(
            f"Fichier introuvable : {csv_path}"
        )

    # 3. Creation du dossier databases
    db_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # 4. Connexion a DuckDB
    con = duckdb.connect(str(db_path))

    try:

        # 5. Creation du schema
        con.execute("""
            CREATE SCHEMA IF NOT EXISTS raw
        """)

        # 6. Ingestion des observations
        con.execute("""
            CREATE OR REPLACE TABLE
                raw.weather_observations AS
            SELECT *
            FROM read_parquet(?)
        """, [str(parquet_path)])

        # 7. Ingestion des villes
        con.execute("""
            CREATE OR REPLACE TABLE raw.cities AS
            SELECT *
            FROM read_csv_auto(?)
        """, [str(csv_path)])

        # 8. Comptage des observations
        weather_count = con.execute("""
            SELECT COUNT(*)
            FROM raw.weather_observations
        """).fetchone()[0]

        # 9. Comptage des villes
        cities_count = con.execute("""
            SELECT COUNT(*)
            FROM raw.cities
        """).fetchone()[0]

        print("Ingestion terminee avec succes")
        print(f"Observations : {weather_count}")
        print(f"Villes : {cities_count}")

    finally:

        # 10. Fermeture de la connexion
        con.close()


if __name__ == "__main__":
    ingest_data()
