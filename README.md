# Yartix Fleet Optimization - HAICK Datathon 2024 🚚

## À propos du projet

Ce projet a été développé dans le cadre de ma participation au **Datathon HAICK 2024**. Il s'agit d'un problème d'optimisation de flotte de véhicules (Vehicle Routing Problem - VRP) pour l'entreprise Yartix.

## Description du problème

Le défi consistait à optimiser les itinéraires de livraison d'une flotte de camions partant du dépôt de Kharouba (Alger, Algérie). L'objectif était de minimiser les distances parcourues tout en respectant les contraintes de type de camion pour chaque point de livraison.

### Contraintes
- Point de départ/arrivée : Dépôt de Kharouba (36.745812°N, 3.097812°E)
- Deux types de camions : **large** et **small**
- Chaque point de livraison (POI) n'autorise qu'un type spécifique de camion
- 54 points de livraison à desservir

## Structure du projet

```
.
├── coordonnée GPS et type camion - Feuil1.csv  # Données des POI avec coordonnées GPS
├── distance_matrix.csv                          # Matrice des distances entre tous les points
├── distance.py                                  # Script pour calculer les distances via OSRM API
├── yartix_fleet_simple.ipynb                   # Notebook principal avec l'algorithme
├── yartix_fleet_simple_modified.ipynb          # Version modifiée du notebook
└── submission*.csv                             # Fichiers de soumission (différentes itérations)
```

## Approche technique

### 1. Calcul des distances
- Utilisation de l'API **OSRM** (Open Source Routing Machine) pour calculer les distances réelles entre les points
- Création d'une matrice de distances complète pour tous les POI

### 2. Algorithmes d'optimisation
- **Algorithme 2-opt** : Optimisation locale pour améliorer les itinéraires
- **Exploration exhaustive** : Pour les petits sous-ensembles de points
- **Algorithme glouton** : Construction d'itinéraires initiaux

### 3. Stratégie de résolution
1. Séparation des POI selon le type de camion autorisé
2. Optimisation indépendante pour chaque type de flotte
3. Minimisation de la distance totale parcourue

## Technologies utilisées

- **Python 3.x**
- **Pandas** : Manipulation des données
- **NumPy** : Calculs numériques
- **NetworkX** : Algorithmes de graphes
- **Requests** : Appels API OSRM
- **Jupyter Notebook** : Développement et expérimentation

## Installation

```bash
# Cloner le repository
git clone <your-repo-url>
cd Yartix-fleet

# Installer les dépendances
pip install pandas numpy networkx requests jupyter
```

## Utilisation

1. **Générer la matrice de distances** (si nécessaire) :
```bash
python distance.py
```

2. **Exécuter le notebook** :
```bash
jupyter notebook yartix_fleet_simple.ipynb
```

## Fichiers de données

### coordonnée GPS et type camion - Feuil1.csv
Contient pour chaque POI :
- `ID_POI` : Identifiant unique du point
- `Longitude` : Coordonnée GPS (longitude)
- `Latitude` : Coordonnée GPS (latitude)
- `Authorized Truck Type` : Type de camion autorisé (large/small)

### distance_matrix.csv
Matrice symétrique des distances (en km) entre tous les POI, calculée via OSRM.

## Résultats

Au cours du datathon, j'ai généré **99 soumissions différentes** en testant diverses variations d'algorithmes et de paramètres pour améliorer progressivement les résultats.

## Améliorations possibles

- [ ] Implémenter des algorithmes métaheuristiques (Simulated Annealing, Genetic Algorithm)
- [ ] Prendre en compte les fenêtres horaires de livraison
- [ ] Ajouter des contraintes de capacité des camions
- [ ] Optimisation multi-objectifs (distance + temps + coût)
- [ ] Parallélisation des calculs

## Auteur

Développé dans le cadre de ma participation au **HAICK Datathon 2024**

## Licence

Ce projet a été développé à des fins éducatives et de compétition.

---

*Datathon HAICK 2024 - Vehicle Routing Problem (VRP)*
