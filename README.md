# Togo Weather Data Platform

## 1. Présentation

Togo Weather Data Platform est un projet pédagogique d'ingénierie des données destiné à construire progressivement une plateforme de collecte, de traitement, de stockage et d'analyse des données météorologiques au Togo.

Cette première version se concentre sur l'ingestion locale des données avec Python et DuckDB.

## 2. Objectifs

- Construire un pipeline d'ingestion automatisé.
- Manipuler les formats CSV et Parquet.
- Stocker les données dans une base analytique persistante.
- Vérifier les fichiers sources avant leur chargement.
- Garantir la reproductibilité des traitements.
- Développer des compétences pratiques en Data Engineering.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Développement du pipeline |
| DuckDB | Stockage et analyse des données |
| SQL | Ingestion et interrogation des tables |
| Parquet | Stockage orienté colonnes |
| CSV | Données de référence |
| Pathlib | Gestion des chemins |
| uv | Gestion des dépendances Python |
| Jupyter Notebook | Exploration et validation |
| Git et GitHub | Gestion des versions |

## 4. Architecture du pipeline

```text
Fichier Parquet          Fichier CSV
(Observations)           (Villes)
       |                     |
       +----------+----------+
                  |
          Verification
           des fichiers
                  |
              ingest.py
                  |
            weather.duckdb
                  |
          +-------+-------+
          |               |
raw.weather_observations  raw.cities
```

## 5. Organisation du projet

```text
togo-weather-data-platform/
├── data/
│   ├── raw/
│   │   └── weather_observations_fictives.parquet
│   └── reference/
│       └── cities_reference.csv
├── databases/
│   └── weather.duckdb
├── notebook/
├── src/
│   └── ingest.py
├── README.md
├── DECISIONS.md
└── LESSONS_LEARNED.md
```

## 6. Description des données

Les données utilisées dans cette première version sont fictives et destinées exclusivement à l'apprentissage.

### Observations météorologiques

| Attribut | Type attendu | Description |
|---|---|---|
| city | VARCHAR | Nom de la ville |
| observation_date | DATE | Date de l'observation |
| temperature_max | DOUBLE | Température maximale |
| temperature_min | DOUBLE | Température minimale |
| precipitation | DOUBLE | Quantité de précipitations |
| wind_speed | DOUBLE | Vitesse du vent |

### Référentiel géographique

Le fichier cities_reference.csv contient les informations de référence relatives à cinq villes togolaises.

## 7. Prérequis

- Python 3.11
- uv
- Git
- DuckDB

## 8. Installation

Cloner le dépôt principal :

```powershell
git clone https://github.com/Dhafiz93/data-engineering-mastery.git

cd data-engineering-mastery

uv sync --locked
```

Les fichiers de données exclus par le fichier .gitignore doivent être disponibles localement avant l'exécution du pipeline.

## 9. Exécution

Depuis la racine du dépôt principal :

```powershell
cd togo-weather-data-platform

uv run python src/ingest.py
```

## 10. Résultats obtenus

```text
Ingestion terminee avec succes
Observations : 30
Villes : 5
```

| Indicateur | Résultat |
|---|---:|
| Observations météorologiques chargées | 30 |
| Villes référencées | 5 |
| Tables alimentées | 2 |

## 11. Fonctionnement du pipeline

Le pipeline réalise les opérations suivantes :

1. Identification du répertoire racine du projet.
2. Construction des chemins vers les fichiers sources.
3. Vérification de l'existence des fichiers.
4. Création du répertoire de stockage si nécessaire.
5. Connexion à DuckDB.
6. Création du schéma raw.
7. Chargement des observations météorologiques.
8. Chargement du référentiel des villes.
9. Comptage des enregistrements chargés.
10. Fermeture de la connexion.

## 12. Limites actuelles

- Utilisation de données fictives.
- Absence de collecte automatisée depuis une API.
- Contrôles de qualité encore élémentaires.
- Absence d'or