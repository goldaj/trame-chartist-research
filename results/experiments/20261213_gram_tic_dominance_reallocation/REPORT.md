# TIC : le moteur dominant n'a pas la même robustesse à total conservé ou libre
Mesurer le rayon maximal d'une perturbation admissible par ligne (borne **ouverte**, une égalité peut apparaître à la limite). Normalisation par la somme des trois amplitudes absolues, sans utiliser le total près de zéro.

| Mois | Composante dominante | Rayon réallocation à somme fixe | Rayon révision libre |
|---|---|---:|---:|
| Mars 2020 | Bancaire positive | 38,25 % | 27,91 % |
| Avril 2020 | Court terme/custodie positive | 12,03 % | 6,02 % |
| Mai 2020 | Bancaire négative | 24,46 % | 12,23 % |

Exemple avril : jusqu'à **52,4 Md USD** par ligne ne fait pas perdre à la composante court terme sa première place si la somme des lignes est conservée ; sans cette contrainte, la borne tombe à **26,2 Md**. Quand deux grands postes ont des signes opposés, faire varier leurs valeurs de la même façon agit en sens opposé sur leurs amplitudes mais doit être financé par le troisième poste si le total est fixe. Le calcul est exact sous hypothèses (2 744 comparaisons de grille, sommets et symétrie). **Les seuils sont des distances au changement de régime, pas des révisions historiques, ni des probabilités, ni des performances.** Les véritables révisions TIC peuvent changer le total, donc le rayon révision libre est le témoin prudent pour un premier port.

Utilité pour TRAME : séparer signe du flux global, identité du contributeur et marge de robustesse, sans multiplier les catégories rares. Ne retenir un effet marché qu'après inventaire de millésimes avant 2022 et comparaison à la composition brute sur le même support et le même âge. Trois éditions uniquement, aucun fit.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json) · [Données publiques et heures](../20261213_world_tic_cross_border_first_vintages/REPORT.md). Deux relectures identiques.
