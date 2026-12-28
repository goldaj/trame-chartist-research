# Transfert J+1 · horloges aire/corde des autres actifs

[Protocole avant résultat](https://github.com/goldaj/trame-chartist-research/blob/b45047e8e74e2cb57acd352582e2226fe3f9b323/results/experiments/20261228_world_d1_peer_chord_area_clocks/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

96 évaluations sur quatre cibles, deux fenêtres, douze bras. 16 fichiers Bitstamp historiques SHA conformes, 6 561 mots synthétiques × cinq horloges ; 262 440 contrôles de préfixe et réflexion, 1 277 paires de durées décalées exactement. Le code teste la propriété de première fermeture (n≥4) dans la branche AREA pour chaque fermeture stricte. Les valeurs sont des exactitudes équilibrées (%) et bornes descriptives d'écart en points.

| Cible | DEV | TRAIN/DEV | LAST | COUNT | AREA | Borne inf. vs COUNT | REVERSE | FIX4 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 330/365 | 51,005 | 51,968 | 49,940 | -6,336 | 50,490 | 49,958 |
| ETH | 2019 | 330/365 | 56,510 | 53,396 | 54,317 | -2,369 | 54,257 | 53,053 |
| XRP | 2019 | 330/365 | 58,100 | 56,689 | 54,615 | -7,497 | 55,988 | 55,370 |
| LTC | 2019 | 330/365 | 53,709 | 54,332 | 53,574 | -4,796 | 52,583 | 52,035 |
| BTC | 2020–21 | 695/731 | 57,362 | 59,011 | 52,674 | -9,426 | 56,982 | 56,927 |
| ETH | 2020–21 | 695/731 | 55,271 | 55,506 | 52,258 | -6,009 | 53,488 | 54,110 |
| XRP | 2020–21 | 695/731 | 56,684 | 57,029 | 53,375 | -6,932 | 53,643 | 53,961 |
| LTC | 2020–21 | 695/731 | 53,245 | 51,533 | 52,385 | -1,851 | 51,197 | 52,054 |

Pour BTC sur 2020–21, AREA change 210 décisions contre COUNT : 83 réparations et 127 dégradations, −44 réponses justes, borne −9,426 points. Les trois pairs émettent 490 tokens AREA pendant les origines évaluées, 510 REVERSE, 399 UNIT, 546 FIX ; le vote AREA diffère du vote REVERSE sur 464 jours, UNIT sur 463, FIX sur 432, CLOCK-LAG sur 343. Le découpage est donc réellement différent mais moins utile que COUNT et les témoins plusieurs années. CLOCK-LAG 57,215 % et REVERSE 56,982 % restent eux aussi sous COUNT. Pour ETH 2019, TOKEN-LAG 57,099 % et LTC 57,838 % ont des bornes positives face à COUNT seulement ; ETH 2020–21 55,422 %, LTC 51,633 %, pas de transport. UNIT LTC 2020–21 53,362 % au-dessus de COUNT mais borne négative. Aucune hypothèse de promotion, pas de réajustement ni de nouvelle comparaison post-sélection.

Les 96 évaluations représentent des variantes et des fenêtres, pas 96 nouvelles grammaires. RESET sur séries contiguës, temps UTC et vrai contenu conservé. Pas d'affirmation de causalité économique. Les scores CUT 55,308 % H+1 et TWIN 56,317 % J+1 restent descriptifs, vecteurs gelés non reproduits. Réserve 2022–26 fermée, aucun prix, poids, prévision individuelle ni conseil de placement publié. Ce test n'apporte pas de nouvelle voie vers 60 %.
