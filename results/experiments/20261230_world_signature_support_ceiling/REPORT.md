# Capacité des signatures multi-actifs — diagnostic

Protocole fixé avant exécution : [03835781563de78b59d69943b0601e1571f38cf8](https://github.com/goldaj/trame-chartist-research/commit/03835781563de78b59d69943b0601e1571f38cf8). Suite à [la mutualisation](../20261230_world_pooled_repair_support/REPORT.md) et au [diagnostic des collisions BTC](../20261230_d1_signature_collision_ceiling/REPORT.md).

## Résultat

| Signature | Fenêtre | Oracle commun 4 actifs | Moyenne oracles séparés | Oracle BTC libre | BTC, support natif | BTC, pool étranger | BTC, apparié | BTC, support pool |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 2019 | 54.831 | 54.831 | 51.005 | 51.005 | 51.005 | 51.005 | 365/365 |
| LAST | 2020–21 | 55.641 | 55.641 | 57.362 | 57.362 | 57.362 | 57.362 | 731/731 |
| COUNT | 2019 | 56.596 | 57.324 | 53.961 | 52.031 | 52.431 | 52.031 | 304/365 |
| COUNT | 2020–21 | 57.519 | 57.792 | 59.495 | 57.362 | 57.846 | 57.362 | 634/731 |
| BODY | 2019 | 58.063 | 59.078 | 55.339 | 51.714 | 52.248 | 51.714 | 285/365 |
| BODY | 2020–21 | 57.650 | 58.357 | 60.230 | 57.362 | 57.846 | 57.362 | 611/731 |
| VOL | 2019 | 58.374 | 60.128 | 56.518 | 51.714 | 52.114 | 51.714 | 248/365 |
| VOL | 2020–21 | 58.183 | 58.914 | 60.527 | 57.362 | 57.846 | 57.362 | 509/731 |
| SPAN | 2019 | 57.839 | 58.990 | 55.572 | 51.714 | 54.575 | 51.714 | 322/365 |
| SPAN | 2020–21 | 57.692 | 58.176 | 60.178 | 57.362 | 58.324 | 57.362 | 645/731 |
| BODY+VOL | 2019 | 59.952 | 62.704 | 58.279 | 51.714 | 52.114 | 51.714 | 248/365 |
| BODY+VOL | 2020–21 | 58.956 | 60.503 | 62.035 | 57.362 | 57.846 | 57.362 | 509/731 |
| BODY+SPAN | 2019 | 59.165 | 61.339 | 56.768 | 51.714 | 52.197 | 51.714 | 258/365 |
| BODY+SPAN | 2020–21 | 58.122 | 59.686 | 61.676 | 57.362 | 57.846 | 57.362 | 535/731 |
| VOL+SPAN | 2019 | 60.750 | 63.815 | 59.293 | 51.714 | 52.114 | 51.714 | 248/365 |
| VOL+SPAN | 2020–21 | 58.997 | 60.400 | 62.307 | 57.362 | 57.846 | 57.362 | 509/731 |
| BODY+VOL+SPAN | 2019 | 62.055 | 65.728 | 60.407 | 51.714 | 52.114 | 51.714 | 248/365 |
| BODY+VOL+SPAN | 2020–21 | 60.568 | 62.540 | 64.336 | 57.362 | 57.846 | 57.362 | 509/731 |
| COUNT+BODY+VOL+SPAN | 2019 | 62.055 | 65.728 | 60.407 | 51.714 | 52.114 | 51.714 | 248/365 |
| COUNT+BODY+VOL+SPAN | 2020–21 | 60.568 | 62.540 | 64.336 | 57.362 | 57.846 | 57.362 | 509/731 |

Tous les nombres sont des plafonds de BA (%) **conditionnels à une table fixe de décisions par signature**, ajustée avec les réponses MONITOR connues. Aucun n'est un score de prévision. Les trois colonnes restreintes reviennent à LAST ajusté uniquement sur TRAIN si la cellule ne dispose pas de cinq exemples de chaque classe du support considéré. LAST libre n'est pas nécessairement LAST ajusté (2019 : 51,005 oracle contre 48,995 ajusté). Les poids du plafond commun sont 1/(8 × effectif de la classe dans l'actif), alors que les plafonds individuels donnent une décision indépendante à chaque actif.

- **2020–21 BTC :** BODY+VOL+SPAN peut rétrospectivement atteindre 64,336 % libre, mais seulement 57,362 % avec support natif, 57,846 % avec 444 lignes étrangères et 57,362 % avec 148 lignes appariées. La signature jointe compte 85 cellules, 125 origines absentes du TRAIN natif, 87 absentes du pool, 509/731 supportées par le pool (481 natif) et 670/731 origines dans des cellules contradictoires. Le pool ne libère donc pas réellement la capacité restante.
- **SPAN seul**, le meilleur plafond restreint pool sur BTC récent, atteint 58,324 % même avec le futur connu (645/731 origines supportées). Le COUNT seul n'atteint pas 60 % même libre (59,495 %).
- **2019 :** triplet libre BTC 60,407 %, restreint pool 52,114 %. Aucun des dix plafonds restreints ne dépasse 60 sur BTC dans les deux fenêtres. La table commune du triplet 62,055/60,568 % reste sous les moyennes des tables séparées 65,728/62,540 %. Un même code ne doit donc pas être traité comme une classe de décision universelle. Ajouter COUNT au triplet ne change aucun de ces plafonds affichés.
- Conditionnement important : une règle structurée qui partage l'information entre cellules, une source nouvelle ou une règle variant de manière causale dans le temps n'est pas bornée par ce diagnostic. Ne pas sélectionner une partition à partir du maximum MONITOR. Prochaines hypothèses : construire un état compact dont le support est démontré sur TRAIN/CAL avant toute comparaison, ou ajouter de l'information indépendante admissible ; ne plus simplement multiplier les rangs ni augmenter le volume de lignes corrélées.

## Contrôles

16 SHA exacts des entrées déjà admises, 148 dates TRAIN, 14 cas exhaustifs de tables de trois cellules et deux classes comparés à la formule, 188 préfixes causaux, deux exécutions identiques (4,686 et 4,731 s, SHA-256 `ca2cf5ec18ff0f204be6d028bff12f1c04e46c6157663116f6f105bcb5c9daef`). Le maximum commun ne dépasse jamais la moyenne des maxima séparés. Détails agrégés par actif et fenêtre dans metrics.json. Aucun prix ni prédiction individuelle en dépôt. Réserve 2022–26 fermée. Compteurs de lots prédictifs inchangés : 661 lots, 47 757 évaluations/rejeux ; 5 341 rapports historiques relus, 3 033 restants.
