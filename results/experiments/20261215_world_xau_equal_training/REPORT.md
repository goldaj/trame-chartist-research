# XAU/USD H+1 : changer le mois de fit sans changer sa taille

Fit sur 20 journées complètes, soit 180 heures, pour chacun des deux corpus mai et juin 2019. Même moteur, tests distincts juin 2020/21, 198 heures et 22 jours à chaque fois. Reproduction exacte du bras juin du pilote précédent. Exécution de `check.cjs` : fournir dans l'ordre les quatre CSV originaux mai 2019, juin 2019, juin 2020 et juin 2021 ; voir les SHA de blobs dans `metrics.json`.

| Bras | 2020 fit mai / juin | 2021 fit mai / juin |
|---|---:|---:|
| Rendements | 54,92 / 50,32 % | 55,79 / 53,76 % |
| OHLC | 54,42 / 47,74 % | 53,73 / 55,24 % |
| OHLC + dates | 55,95 / 48,18 % | 52,76 / 57,08 % |
| OHLC + dates tournées | 50,93 / 51,70 % | 55,85 / 49,96 % |

Le modèle simple entraîné en mai fait mieux sur les deux lots, mais les écarts incluent zéro au bootstrap par jour, comme pour tous les bras. Les dates d'extrêmes inversent leur avantage en changeant le mois d'apprentissage (92 puis 97 décisions différentes). À durée égale, la fenêtre reste un facteur important ; ce test n'isole pas la saison des conditions de marché. Pas de généralisation au résultat GLD, pas de signal promu, réserve fermée.
