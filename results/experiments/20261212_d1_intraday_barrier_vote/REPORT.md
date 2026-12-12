# Le vote des franchissements intrajour dégrade J+1

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Ordre des barrières](../20261212_h1_barrier_order_pilot/REPORT.md). **712 jours appariés** sur deux années Bitstamp, chacun avec 24 heures complètes et prédécesseur commun, hors semaines de découverte. Aucune valeur réservée ni prédiction par cas publiée.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | **56,325 %** | **0,246701** | – |
| Vote M1 | 49,004 % | 0,250876 | 115 / 168 |
| Vote M5 | 48,568 % | 0,250819 | 112 / 168 |
| Ordre imputé par corps H1 | 47,988 % | 0,250964 | 113 / 174 |
| Vote M1 du jour précédent | 47,666 % | 0,250792 | 109 / 170 |

La lecture M1 change le vote dans **15 jours sur 712** face à M5. Elle évite trois erreurs nettes supplémentaires, mais reste **7,321 points sous TWIN**, intervalle mensuel **[−10,789 ; −3,586]**. Une règle de continuation plus précise au niveau de la représentation ne devient pas un bon correcteur quotidien. Ne pas inverser rétrospectivement le signe pour fabriquer un gain sur ce lot. Réserve fermée, aucun compteur mis à jour.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_intraday_barrier_vote/check.py results/experiments/20261212_h1_barrier_order_pilot/check.py results/experiments/20261212_gram_barrier_resolution_refinement/check.py`.