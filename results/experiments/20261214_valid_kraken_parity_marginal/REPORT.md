# Kraken J+1 — Le régime d’apprentissage change les signaux

En 2021, sur 364 origines et 361 couvertes par les deux sources, les corrections du consensus appris en 2020 et celles du consensus appris en 2017–19 sont **entièrement disjointes** pour chacun des panneaux. On mesure ici des bascules par rapport à TWIN, pas des rendements.

| BTC | Train 2020, réparations/dégâts | Train 2017–19, réparations/dégâts | Réparations communes | Oracle de l’union | Changements longs permutés : réparations hors bras court, Q05/Q50/Q95 |
|---|---:|---:|---:|---:|---:|
| Bitstamp | 31/21 | 48/77 | 0 | 77,546 % | 38/45/52 |
| Kraken | 17/16 | 32/51 | 0 | 69,168 % | 28/34/40 |

Le bras long n’ajoute pas plus de réparations nouvelles que la plage centrale des 512 témoins appariés par mois et direction. Il ajoute beaucoup de dégâts. La disjonction est réelle sur cette grille, mais insuffisante pour justifier un routeur prospectif. L’oracle connaît la réponse, peut changer à chaque origine et peut garder TWIN ; ce n’est ni un score de prévision, ni une validation indépendante. Pas d’accès à 2022–26.

Rejeu : `python check.py ETH_H1_PRE2022.csv BITSTAMP_MINUTE_DIR D1_REFERENCE.npz XBT_H1_PRE2022.csv`. Le code vérifie les empreintes des sources utilisées et n’écrit que des agrégats.
