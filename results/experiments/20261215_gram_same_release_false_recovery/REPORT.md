# GRAM · Les retours dans un lot ne sont pas des annonces successives

15 625 trajectoires synthétiques exhaustives ; même valeur terminale avec les trois calendriers. La règle arme à distance 2, clôt au retour à zéro.

| Horloge de disponibilité | Retours historiques | Retours entre publications | Communs au même bord | Retours d’information décalés |
|---|---:|---:|---:|---:|
| 2 publications de 3 valeurs | 5 456 | 742 | 540 | 202 |
| 3 publications de 2 valeurs | 5 456 | 1 610 | 1 244 | 366 |
| 6 publications unitaires | 5 456 | 5 456 | 5 456 | 0 |

Avec deux publications de trois valeurs, **3 420 retours historiques ont lieu à l’intérieur d’un lot** et 1 496 autres clôturent au bord sans correspondance au même bord sur l’horloge de disponibilité. Les 202 retours d’information non appariés ne sont pas des trajectoires qui n’auraient jamais connu de retour : dans cette fixture aucun chemin n’a un retour d’information sans au moins un retour historique. Le décompte des instants d’action et celui des formes rétrospectivement connues sont deux objets distincts ; à stocker sur deux canaux. Cas unitaire exact et 343 750 tests de préfixe réussis. Rejouer `python check.py`. Aucun prix ou résultat de marché.
