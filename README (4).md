# 🇳🇵 Prédire les dommages du séisme de 2015 au Népal

Projet de data science en **classification binaire** : prédire si un bâtiment a subi des **dommages sévères** (niveaux 4 ou 5) lors du séisme de Gorkha d'avril 2015, à partir de ses caractéristiques physiques et, selon la leçon, de la démographie des ménages.

Le notebook regroupe cinq leçons (traduites et complétées en français) qui vont de l'interrogation de bases de données SQL jusqu'à un workflow de classification de bout en bout.

---

## 📚 Contenu du notebook

Fichier principal : `Projet4_Nepal_Lecons_1_a_5_FR.ipynb`

| Leçon | Thème | Ce que vous y trouverez |
|-------|-------|--------------------------|
| **1** | Bases de données : SQLite vs DuckDB | Normalisation, clés PK/FK, ordre d'exécution SQL, `INNER JOIN` / `LEFT JOIN`, OLTP vs OLAP, requêtes directes sur CSV avec `read_csv_auto()`, création du module `duckdb_wrangle.py` |
| **2** | Régression logistique | Sigmoïde, séparation entraînement/test, fuite de données, encodage One-Hot, `Pipeline`, accuracy / precision / recall, matrice de confusion, ROC/AUC, rapports de cotes |
| **3** | Arbres de décision | Découpage récursif, impureté de Gini, compromis biais-variance, séparation entraînement/validation/test, courbe de validation (`max_depth`), importance des variables, `plot_tree` |
| **4** | Démographie et équité | `JOIN` à quatre tables, `GROUP BY` / `HAVING`, variables à forte cardinalité (castes), analyse par municipalité, analyse d'équité |
| **5** | Devoir de synthèse | Pipeline complet sur le district de **Kavrepalanchok** : SQL → wrangling → arbre de décision → évaluation → interprétation |

---

## 🗂️ Les données

L'enquête post-séisme repose sur **quatre tables liées** :

| Table | Rôle |
|-------|------|
| `building_structure` | Caractéristiques physiques des bâtiments (âge, fondation, toit, hauteur, surface…) |
| `building_damage` | Évaluation post-séisme (`damage_grade`, niveaux 1 à 5) |
| `household_demographics` | Informations sur les ménages (caste, sexe du chef de ménage…) |
| `id_map` | Table de liaison bâtiments ↔ ménages, avec `district_id` et `vdcmun_id` |

**Cible binaire :** `severe_damage = 1` si niveau 4 ou 5, sinon `0`.

> ⚠️ **Les données ne sont pas incluses dans ce dépôt.** Placez-les à la racine du projet avant d'exécuter le notebook :
>
> ```
> .
> ├── data/
> │   ├── building_structure.csv
> │   ├── building_damage.csv
> │   ├── household_demographics.csv
> │   └── id_map.csv
> ├── nepal.sqlite
> └── Projet4_Nepal_Lecons_1_a_5_FR.ipynb
> ```

---

## 🛠️ Installation

**Prérequis :** Python 3.9+ et Jupyter.

```bash
# 1. Cloner le dépôt
git clone https://github.com/<votre-nom-utilisateur>/<nom-du-depot>.git
cd <nom-du-depot>

# 2. (Optionnel) créer un environnement virtuel
python -m venv venv
source venv/bin/activate      # Windows : venv\Scripts\activate

# 3. Installer les dépendances
pip install pandas numpy matplotlib seaborn scikit-learn category_encoders duckdb jupyter
```

---

## ▶️ Utilisation

```bash
jupyter notebook Projet4_Nepal_Lecons_1_a_5_FR.ipynb
```

Exécutez les cellules **dans l'ordre** : la Leçon 1 génère le module `duckdb_wrangle.py` (via `%%writefile`) qui est ensuite importé par les Leçons 2 et 3 :

```python
from duckdb_wrangle import wrangle_nepal_data

# Données du district de Gorkha (district_id = 4)
df = wrangle_nepal_data("./data", district_id=4)
```

---

## 📈 Principaux résultats

| Élément | Résultat |
|---------|----------|
| Taux de dommages sévères à **Gorkha** | ≈ 64 % (référence : prédire toujours « sévère ») |
| Régression logistique (Gorkha) | ≈ 71 % d'accuracy sur le test |
| Arbre de décision (Gorkha) | ≈ 71 % d'accuracy sur le test, `max_depth` optimal autour de 6 à 8 |
| Taux de dommages sévères à **Kavrepalanchok** | ≈ 55 % |

**Enseignements :**

- Les variables **structurelles** (type de fondation, type de toit, âge, hauteur) dominent la prédiction.
- Ajouter des variables démographiques n'améliore pas sensiblement la précision.
- Pour la réponse aux catastrophes, le **recall** compte davantage que la precision : manquer un bâtiment endommagé (faux négatif) coûte bien plus qu'une fausse alerte.
- Les corrélations observées entre caste et dommages reflètent des facteurs **structurels et géographiques**, pas un effet causal de l'identité de caste.

> Les valeurs exactes dépendent des données et de l'environnement : relancez le notebook pour reproduire vos propres chiffres.

---

## 🧠 Notions abordées

`SQL` · `JOIN` · `DuckDB` · `SQLite` · `OLTP / OLAP` · `Classification binaire` · `Régression logistique` · `Arbre de décision` · `One-Hot Encoding` · `Pipeline scikit-learn` · `Fuite de données` · `Surapprentissage` · `Compromis biais-variance` · `Precision / Recall / ROC-AUC` · `Importance des variables` · `Équité algorithmique`

---

## 📁 Structure du dépôt

```
.
├── Projet4_Nepal_Lecons_1_a_5_FR.ipynb   # Notebook principal (Leçons 1 à 5)
├── duckdb_wrangle.py                      # Généré par la Leçon 1
├── data/                                  # Fichiers CSV (non inclus)
├── nepal.sqlite                           # Base SQLite (non incluse)
└── README.md
```

---

## 👤 Auteur

**Yeo Tenegnigui** — Master 1 Data Science, INPHB-IDSI (Côte d'Ivoire)
GitHub : [@yeotenegnigu](https://github.com/yeotenegnigu)

---

## 📄 Licence

À définir (par exemple MIT). Le contenu pédagogique et les données d'origine restent soumis aux conditions de leurs auteurs et fournisseurs respectifs.
