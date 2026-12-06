"""
duckdb_wrangle.py

Module de préparation des données pour le Projet 4 : prédiction des dommages du séisme au Népal.
Ce module fournit des fonctions pour interroger des données CSV avec DuckDB pour des tâches de classification.

Utilisation :
    from duckdb_wrangle import wrangle_nepal_data

    # Toutes les données (défaut)
    df = wrangle_nepal_data("./data4")

    # Un district précis (p. ex. Gorkha = district_id 4)
    df_gorkha = wrangle_nepal_data("./data4", district_id=4)
"""

import duckdb
import pandas as pd


def wrangle_nepal_data(csv_path="./data4", district_id=None):
    """
    Récupère et prépare les données du séisme au Nepal pour la classification binaire.

    Cette fonction lit les fichiers CSV avec DuckDB, joint la structure des bâtiments
    aux dommages, et crée la cible binaire 'severe_damage'
    (1 = niveau 4 ou 5, 0 = niveau 1 à 3). La colonne damage_grade est ensuite supprimée
    pour éviter la fuite de la cible.

    Paramètres :
    -----------
    csv_path : str
        Chemin vers le dossier de données (défaut : "./data4")
    district_id : int, optionnel
        Filtre sur un district précis (p. ex. 4 pour Gorkha).
        Si None, renvoie tous les districts.

    Retourne :
    --------
    pd.DataFrame
        DataFrame avec les variables et la cible 'severe_damage'
    """
    # Construire les chemins de fichiers
    structure_path = f"{csv_path}/building_structure.csv"
    damage_path = f"{csv_path}/building_damage.csv"

    # Construire la clause WHERE
    where_clause = "WHERE b.damage_grade IS NOT NULL"
    if district_id is not None:
        where_clause += f" AND i.district_id = {district_id}"

    # Toujours joindre id_map pour obtenir district_id
    query = f"""
        SELECT DISTINCT
            s.building_id,
            i.district_id,
            s.age_building,
            s.plinth_area_sq_ft,
            s.height_ft_pre_eq,
            s.foundation_type,
            s.ground_floor_type,
            b.damage_grade
        FROM read_csv_auto('{structure_path}') s
        JOIN read_csv_auto('{damage_path}') b ON s.building_id = b.building_id
        JOIN read_csv_auto('./data4/id_map.csv') i ON s.building_id = i.building_id
        {where_clause}
    """

    return (
        duckdb.sql(query)
        .df()
        .set_index("building_id")
        .assign(
            severe_damage=lambda x: (
                x["damage_grade"]
                .str.contains("Grade 4|Grade 5")
                .fillna(False)
                .astype(int)
            )
        )
        .drop(columns=["damage_grade"])
    )
