---
license: mit
language:
- en
datasets:
- iris
metrics:
- accuracy
- f1
pipeline_tag: tabular-classification
---

## Model Details
- **Model name** : iris-rf-classifier
- **Author** : Nour HAMMADI
- **Date** : 2026-12-13
- **Version** : 1.0
- **Model type** : RandomForestClassifier (scikit-learn)
- **License** : MIT

## Intended Use
**Intended Use Cases** : classifier une fleur d'iris en 3 espèces (setosa, versicolor, virginica) à partir de 4 mesures (longueur et largeur des sépales et des pétales). Modèle pédagogique destiné aux apprenants et aux data scientists, dans un contexte de formation et d'expérimentation.

**Out-of-scope Use** : pas adapté à un usage en production. Pas conçu pour des décisions à fort enjeu (botanique professionnelle, recherche scientifique, agriculture). Ne doit pas être utilisé sur d'autres espèces de fleurs ni sur des mesures prises dans des conditions différentes du dataset d'origine.

## Factors (Facteurs)
Les performances dépendent de la **distribution des features d'entrée** : si les mesures de sépales et de pétales sortent des plages observées dans le dataset (autre région, autre instrument de mesure, erreurs de saisie), les prédictions peuvent se dégrader. Elles dépendent aussi de l'**équilibre des classes** : le dataset Iris est parfaitement équilibré (50 exemples par espèce), un déséquilibre en conditions réelles pourrait favoriser certaines classes. Enfin, versicolor et virginica ont des mesures proches, c'est la zone où les erreurs sont les plus probables.

## Metrics (Métriques)
| Métrique | Valeur |
|---|---|
| Accuracy | 1.00 |
| Precision (macro avg) | 1.00 |
| Recall (macro avg) | 1.00 |
| F1-score (macro avg) | 1.00 |

**Pourquoi ces métriques** : pour une classification multi-classes, l'accuracy donne une vue globale. La precision, le recall et le F1-score par classe permettent de vérifier qu'aucune espèce n'est moins bien reconnue. La **macro average** donne le même poids à chaque classe, ce qui évite qu'une classe majoritaire masque les erreurs sur les autres. Pas de seuil de décision spécifique : la classe prédite est celle avec la probabilité la plus élevée.

## Training Data (Données d'entraînement)
- **Dataset** : Iris flower dataset
- **Source** : `sklearn.datasets.load_iris` (dataset de Fisher, 1936)
- **Taille** : 120 exemples (80 % du dataset)
- **Features** : sepal length, sepal width, petal length, petal width (en cm)
- **Cible** : 3 classes (setosa, versicolor, virginica)
- **Limites** : dataset très petit (150 observations au total), mesures issues d'une seule étude historique.

## Evaluation Data (Données d'évaluation)
- **Source** : même dataset que l'entraînement (Iris), split test
- **Taille** : 30 exemples (setosa : 10, versicolor : 9, virginica : 11)
- **Méthode de séparation** : train/test split, ratio 80/20, random_state = 42
- **Prétraitements** : aucun prétraitement spécifique appliqué

## Quantitative Analyses (Analyses quantitatives)
| Classe | Precision | Recall | F1-score | Support |
|---|---|---|---|---|
| setosa | 1.00 | 1.00 | 1.00 | 10 |
| versicolor | 1.00 | 1.00 | 1.00 | 9 |
| virginica | 1.00 | 1.00 | 1.00 | 11 |

Les performances sont **homogènes** entre les 3 classes : aucune espèce n'est moins bien classifiée. Attention : ces résultats reposent sur seulement 30 exemples de test (9 à 11 par classe). Un score parfait sur un si petit échantillon ne garantit pas les mêmes performances sur de nouvelles données.

## Ethical Considerations (Considérations éthiques)
**Risques d'usage** : les risques éthiques sont faibles car le modèle ne traite aucune donnée personnelle et ne prend aucune décision concernant des personnes. Le risque principal serait de l'utiliser dans un contexte à fort enjeu (recherche, botanique professionnelle) en se fiant à son score de 100 %, alors qu'il n'a été validé que sur un petit jeu de test.

**Biais potentiels** : le dataset n'est pas représentatif de la diversité réelle des iris. Il ne contient que 3 espèces et 150 fleurs issues d'une même étude. Les autres espèces, régions et conditions de mesure ne sont pas représentées.

## Caveats and Recommendations (Limites et recommandations)
- **Dataset très petit (150 observations)** → ne pas généraliser les résultats sans validation supplémentaire sur un dataset plus large.
- **Données peu représentatives du monde réel** → tester le modèle sur des données collectées dans des conditions variées (autres lieux, autres instruments) avant tout usage réel.
- **Pas de validation croisée, un seul split train/test** → réaliser une évaluation plus robuste (validation croisée k-fold) avant tout déploiement.
- **Score parfait de 100 %** → ne pas l'interpréter comme une garantie, il s'explique par la simplicité du dataset et la petite taille du jeu de test.

## Reproductibility
Git commit (git_sha): 25c3fbca57d290af3cf2bb24cca6f3fa2175787a
MLflow run_id: N/A (non utilisé dans ce chapitre)
Dataset hash: N/A (non utilisé dans ce chapitre)
