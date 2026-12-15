# VALID J+1 — Les erreurs restantes de l’oracle ne forment pas de séries de jours

Le [menu enrichi](../20261215_valid_d1_lz_oracle_increment/REPORT.md) a été rejoué sans modifier les votes. On compte les jours où **aucun expert** ne propose le bon sens, même si le sélecteur connaît déjà les réponses.

| Période | Plafond avec réponses | Jours sans bonne proposition | Mois touchés | Plus longue série |
|---|---:|---:|---:|---:|
| 2018–19 (730 j) | 97,24 % | 20 | 12/24 | 1 jour |
| 2020–21 (731 j) | 97,75 % | 15 | 12/24 | 1 jour |

Aucune paire de jours adjacents (à 24 h exactes) dans l’un ou l’autre lot. Avec des permutations à nombre de cas identique, stratifiées par sens vrai et sens TWIN, les médianes de paires sont 1 puis 0 ; les intervalles centraux des témoins vont de 0 à 3 et de 0 à 2. Il n’y a pas d’excès d’erreurs consécutives à exploiter dans ces deux lots. La rareté du résidu rend le test peu puissant ; cela n’écarte pas une concentration par événement, régime ou heure de réception.

Ce diagnostic ne dit pas où choisir le bon expert en avance, ni que le même menu se maintiendrait dans un autre marché. Avant d’ajouter des modèles pour les 35 cas communs, le coût principal à traiter est la distance entre prévision causale et plafond avec les réponses. Pas de nouvelle validation, ni réserve. [Protocole avant audit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
