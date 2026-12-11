# VALID · ZEC J+1 : contrôle de la persistance inversée

Audit **a posteriori**, sans modèle ni nouveau jeu de données. Sur les lots appariés sans ex æquo du [rejeu 2020](../20261211_d1_zec_2020_replication/REPORT.md) et du [pilote 2021](../20261211_d1_zec_transfer_first_pass/REPORT.md), inverser toutes les prédictions binaires donne exactement 1 moins la précision équilibrée de la persistance : les deux rappels sont complémentés.

| Année | Jours appariés | Règle 2/6 j | Persistance inversée |
|---|---:|---:|---:|
| 2020 | 137 | 45,43 % | 60,12 % |
| 2021 | 77 | 55,19 % | 50,74 % |

Le nombre **60,12 % n'est pas un franchissement de l'objectif** : autre actif, témoin choisi après lecture des résultats, intervalle non établi pour une confirmation et **−9,39 points** sur l'autre lot. En 2020, la règle ne dépasse le témoin inversé que dans 1 des 6 mois ; en 2021 dans 2 des 3 mois comportant les deux classes. Pour de nouveaux transferts, préspécifier persistance, anti-persistance et niveau 50 % en plus de l'EMA ; ne rien réajuster sur ces années.

[Code](reproducibility.cjs). Depuis le dossier parent `results/experiments` : `node 20261211_valid_zec_inverted_persistence/reproducibility.cjs 20261211_d1_zec_2020_replication/metrics.json 20261211_d1_zec_transfer_first_pass/metrics.json`.
