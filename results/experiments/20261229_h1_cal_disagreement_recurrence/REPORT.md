# Récurrence des désaccords H+1

[Préenregistrement](PROTOCOL.md) `8884fc853b0a3234eedbcef25a245fd9fa7c2b66` avant calcul. Transport du diagnostic J1 avec seuil 7 heures et garde 12, sans retoucher les hyperparamètres. TRAIN 4 215, CAL 4 416, deux DEV 1 335 chacun. Les horloges sont établies avec les décodeurs entraînés sur TRAIN, réinitialisées si l'écart temporel dépasse une heure. Aucun label DEV ne contrôle l'horloge. 16 fichiers SHA natifs vérifiés, 18/18 BA et 16/16 statistiques de couples parent exactes, 18 691 fixtures, 364 préfixes, deux replays identiques 4,339/4,707 s (SHA256 des agrégats 964a65d4278951a5bc4abf9d80070fc0080552dc7aecffd8834e2d4d721c3e8e). Bootstrap apparié 1 000 blocs de 24 heures. 114 scores + 16 plafonds diagnostiques. Réserve fermée.

## Résultats

| Fenêtre/donneur | POOL BA % | FAST BA % | SAME BA % | LAG BA % | PARITY BA % | FAST borne vs LAST (pp) | FAST R/D vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep/COUNT8 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 0.000 | 0/0 |
| 2019AugSep/LAG7 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 0.000 | 0/0 |
| 2019AugSep/CLOSELOC | 54.263 | 55.668 | 55.090 | 54.263 | 54.315 | -0.191 | 32/23 |
| 2019AugSep/BODY | 54.388 | 55.118 | 55.003 | 54.045 | 54.431 | -0.812 | 29/27 |
| 2019AugSep/GAP | 54.954 | 54.954 | 54.467 | 54.954 | 54.954 | 0.000 | 0/0 |
| 2019AugSep/WICK | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 0.000 | 0/0 |
| 2019AugSep/ACTIVITY | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 0.000 | 0/0 |
| 2019AugSep/RANGE | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 0.000 | 0/0 |
| 2019NovDec/COUNT8 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 0.000 | 0/0 |
| 2019NovDec/LAG7 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 0.000 | 0/0 |
| 2019NovDec/CLOSELOC | 58.071 | 57.903 | 57.835 | 58.071 | 58.062 | 0.001 | 35/23 |
| 2019NovDec/BODY | 56.814 | 56.780 | 56.725 | 57.056 | 57.208 | -1.129 | 29/32 |
| 2019NovDec/GAP | 57.019 | 57.019 | 56.527 | 57.019 | 57.019 | 0.000 | 0/0 |
| 2019NovDec/WICK | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 0.000 | 0/0 |
| 2019NovDec/ACTIVITY | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 0.000 | 0/0 |
| 2019NovDec/RANGE | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 0.000 | 0/0 |

LAST = 54,954 / 57,019 %. FAST, SAME, LAG et PARITY changent respectivement 316, 382, 22 et 162 décisions vs POOL (16 couples-fenêtres). SAME/LAG/PARITY divergent de FAST sur 834/359/3 056 désaccords respectivement. FAST actif 4/16, SAME 6/16, POOL 4/16. CLOSELOC FAST premier 55,668 % (32R/23D, borne −0,191 contre LAST, +0,187 contre POOL), récent 57,903 % (35R/23D, borne +0,00101 contre LAST mais −0,476 contre donneur, −1,455 contre POOL et LAG, −1,513 contre PARITY). POOL récent 58,071 %, identique LAG. SAME récent 57,835 % borne −0,232 contre LAST. BODY FAST premier 55,118 %, puis 56,780 %, sous LAST récent. Aucun FAST/SAME à borne positive simultanément contre LAST, donneur, POOL, LAG et PARITY. Le choix de la durée a donc une conséquence observable sur des décisions, sans avantage établi. NE PAS ajuster le seuil 7 sur ces fenêtres.

[Code reproductible](run.py) · [Agrégats](METRICS.json). Aucune donnée brute ni prédiction republiée, réserve 2022–2026 fermée.
