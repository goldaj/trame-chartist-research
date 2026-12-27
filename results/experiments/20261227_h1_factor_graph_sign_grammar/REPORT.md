# Transfert horaire des facteurs disjoints

[Protocole](PROTOCOL.md) gelé au commit 7b2ec65be39541cba83c9b86a5be2a77f2f1c059. TRAIN 8751 heures 2018, 40/40 cellules ; 16 SHA-256 vérifiés, fixtures PASS, aucune réserve. Sept familles ajustées, 14 rejeux de fenêtres. BA en %.

| Fenêtre | N | LAST | BAG | JOINT | INDEP | CHAIN | STAR | REVERSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1455 | 54.903 | 51.316 | 55.209 | 54.898 | 54.858 | 55.568 | 54.521 |
| 2019NovDec | 1455 | 57.119 | 54.415 | 56.752 | 56.980 | 56.465 | 56.687 | 57.042 |

STAR +0,666 pp août-septembre, borne −0,239 pp ; novembre-décembre −0,432 pp. Aucun bras ne dépasse LAST avec borne positive. **CHAIN août-septembre : 26 réparations classe 0, 25 dégradations classe 1, total +1 bonne réponse mais BA −0,045 pp** (751 classe 0, 704 classe 1), illustration empirique du contrôle des classes ; ne pas assimiler total de corrections au gain de BA. [Agrégats](metrics.json), [code](run.py), aucun cas, prix, poids publié. Tester sur mêmes quatre répertoires d'archives vérifiées en arguments. Pas de CUT apparié, pas de promotion.
