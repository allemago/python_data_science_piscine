# Python Data Science Piscine 🐍

Une série de modules Python autour de la data science, réalisés dans le cadre de la piscine 42. Chaque module explore un thème différent, du strict minimum Python jusqu'à la manipulation de données et les bonnes pratiques de code.

---

## 📁 Structure du repo

### `python_0_starting` — Les bases de Python
Premier contact avec Python : types natifs (listes, tuples, sets, dicts), formatage de dates, gestion des arguments en ligne de commande, types None/null, encodage en Morse… et pour finir, un clone de `tqdm` pour afficher une barre de progression dans le terminal.

### `python_1_array` — NumPy & traitement d'images
Calcul de l'IMC avec NumPy, manipulation de tableaux 2D, et manipulation d'images : chargement, zoom/crop, transposition, et application de filtres de couleur (rouge, vert, bleu, niveaux de gris, inversion).

### `python_2_datatable` — Pandas & visualisation
Chargement de fichiers CSV avec pandas, puis exploration de données réelles (espérance de vie, population, PIB par habitant). On génère des graphes avec matplotlib : courbes d'espérance de vie pour la France, comparaison de population entre pays, et un scatter plot espérance de vie vs revenu.

### `python_3_oop` — Programmation orientée objet
Héritage, classes abstraites, héritage en diamant… le tout illustré avec des personnages inspirés de Game of Thrones. On implémente aussi une classe `calculator` qui surcharge les opérateurs Python (`+`, `-`, `*`, `/`) et une version avec calcul de produit scalaire et opérations vectorielles.

### `python_4_dod` — Décorateurs, closures & typage avancé
Calcul de statistiques from scratch (moyenne, médiane, quartiles, écart-type, variance), closures avec la fonction `outer`, un décorateur `callLimit` qui limite le nombre d'appels à une fonction, et la génération dynamique d'une classe `Student` avec `dataclasses`.

---

## 🛠️ Langages & outils

- Python 3.10+
- NumPy, Pandas, Matplotlib
- Docker (certains modules)

---

## 🚀 Lancer les exercices

Chaque exercice est dans son propre dossier. La plupart s'exécutent directement :

```bash
python3 ex00/mon_fichier.py
```

Certains modules ont un `Dockerfile` et un script `start.sh` ou `run.sh` pour lancer les exercices dans un environnement isolé.
