# H1 · Une seule place reproduit presque tous les croisements retardés

Même masque de 8 665 heures en 2020 et 8 687 en 2021, même retard d’une heure, aucune cible lue. Pour chaque fermeture inter-places retardée, chercher si l’un des deux marchés donne la même fermeture avec **sa propre copie retardée**.

| Année | Croisements inter-places retardés | Absents des deux témoins locaux | Heure de fermeture différente des deux témoins | Rails de signes déjà identiques |
|---|---:|---:|---:|---:|
| 2020 | 4 737 | 186 (3,93 %) | 453 (9,56 %) | 2 976 |
| 2021 | 4 207 | 71 (1,69 %) | 164 (3,90 %) | 3 437 |

En 2021, **96,10 %** des fermetures à retard artificiel sont donc reproduites **à la même heure** par au moins un témoin avec une seule place. En 2020 : **90,44 %**. Les deux témoins ne sont pas un sélecteur causal averti du gagnant ; cette union sert à décrire l’alias, pas à produire une décision. Les cas non reproduits ne sont pas des gains de direction. Les [36 croisements synchrones 2021](../20261213_h1_venue_matching_cross_pressure/REPORT.md) restent à part. Aucun ajustement, accès réserve ou export de données par fenêtre. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).