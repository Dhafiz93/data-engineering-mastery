# Retour d'expérience : Togo Weather Data Platform

## 1. Objectif du projet

Construire un premier pipeline d'ingestion de données météorologiques avec Python et DuckDB, à partir de fichiers CSV et Parquet.

## 2. Technologies utilisées

- Python
- DuckDB
- SQL
- Apache Parquet
- CSV
- Pathlib
- Jupyter Notebook
- uv
- Git et GitHub
- Visual Studio Code

## 3. Connaissances théoriques acquises

- Fondamentaux de l'ingénierie des données.
- Cycle de vie et architecture d'un pipeline de données.
- Différence entre ETL et ELT.
- Différence entre Batch Processing et Stream Processing.
- Différence entre OLTP et OLAP.
- Distinction entre les formats CSV, JSON et Parquet.
- Fonctionnement d'une base de données analytique embarquée.
- Principes de persistance et de matérialisation des données.
- Principe d'idempotence.
- Gestion des dépendances et reproductibilité.

## 4. Compétences pratiques développées

- Création et configuration d'un environnement Python avec uv.
- Manipulation des chemins de fichiers avec pathlib.
- Lecture de fichiers CSV et Parquet avec DuckDB.
- Conversion d'un fichier CSV en Parquet.
- Création d'une base de données persistante.
- Création de schémas et de tables SQL.
- Chargement automatisé des données avec Python.
- Utilisation de paramètres dans les requêtes SQL.
- Comptage des enregistrements avec COUNT(*).
- Utilisation de fetchone(), fetchall() et df().
- Gestion des ressources avec try et finally.
- Vérification de l'existence des fichiers sources.
- Exécution d'un script Python depuis PowerShell.
- Gestion des environnements Python dans Jupyter.

## 5. Difficultés rencontrées et solutions

| Difficulté | Solution apportée |
|---|---|
| Mauvaise organisation des dossiers | Réorganisation de l'arborescence du projet |
| Fichier Python introuvable | Vérification du répertoire courant |
| Fichier Parquet introuvable | Correction du nom et du chemin du fichier |
| Confusion entre parents[0] et parents[1] | Analyse de la hiérarchie des dossiers |
| Verrouillage de la base DuckDB | Fermeture des connexions Jupyter |
| Incompatibilité des versions DuckDB | Identification des différents environnements Python |
| Difficulté à compter les enregistrements | Décomposition de execute(), fetchone() et [0] |
| Difficulté à construire ingest.py | Reconstruction progressive du script et exercices de consolidation |
| Problèmes de téléchargement des dépendances | Utilisation du cache local de uv |

## 6. Résultats obtenus

Le pipeline a été exécuté avec succès.

- Nombre d'observations météorologiques : 30
- Nombre de villes référencées : 5
- Base de données : weather.duckdb
- Mode de traitement : Batch
- Données utilisées : données fictives à usage pédagogique

Les opérations d'ingestion sont regroupées dans un script Python exécutable depuis le terminal.

## 7. Bonnes pratiques retenues

- Éviter les chemins absolus propres à une machine.
- Vérifier l'existence des fichiers avant leur traitement.
- Fermer systématiquement les connexions aux bases de données.
- Utiliser des requêtes SQL paramétrées.
- Maintenir des environnements de développement cohérents.
- Versionner le code et les dépendances.
- Exclure les fichiers sensibles et les bases générées de Git.
- Tester les résultats après chaque ingestion.
- Comprendre le code avant de l'utiliser.

## 8. Compétences à approfondir

- Écriture autonome de scripts Python.
- Manipulation avancée de pathlib.
- Création et utilisation de fonctions Python.
- Paramétrage des scripts avec argparse.
- Gestion avancée des exceptions.
- Tests automatisés avec Pytest.
- Journalisation avec logging.
- Validation de la qualité des données.
- Optimisation des pipelines.

## 9. Bilan personnel

Ce projet m'a permis de passer de la manipulation interactive des données dans Jupyter Notebook à la construction d'un pipeline d'ingestion automatisé et reproductible.

Les difficultés rencontrées m'ont permis de mieux comprendre la gestion des chemins, les environnements Python, les connexions aux bases de données et le diagnostic des erreurs.

Je dois encore consolider mon autonomie en programmation Python afin de pouvoir concevoir et développer des pipelines sans assistance systématique.