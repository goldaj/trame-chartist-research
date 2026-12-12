# D1 — Le sélecteur directionnel apprend un biais haussier, pas les réparations

On apprend sur 1 095 jours 2017–19, dont 216 désaccords. L’avantage pondéré de la version censurée en TRAIN est positif quand TWIN prévoit non-hausse, et négatif quand TWIN prévoit hausse. Le sélecteur appris est donc **exactement le témoin qui favorise la hausse** en cas de désaccord, sur chaque date.

MONITOR : 731 jours 2020–21, 213 désaccords, même cible BTC/USD.

| Bras | BA | Rappel non-hausses / hausses | Réparées / dégradées |
|---|---:|---:|---:|
| TWIN | 56,317 % | 57,36 / 55,28 % | 0 / 0 |
| Censuré | 49,284 % | 43,54 / 55,03 % | 83 / 130 |
| Direction apprise = favoriser hausse | 51,840 % | 34,83 / 68,84 % | 54 / 75 |
| Favoriser non-hausse | 53,762 % | 66,07 / 41,46 % | 29 / 55 |
| Direction × week-end UTC | 54,699 % | 49,85 / 59,55 % | 17 / 25 |
| Week-end décalé d’un jour | 53,684 % | 42,04 / 65,33 % | 40 / 51 |

Direction seule −4,477 points vs TWIN (IC descriptif [−7,173 ; −2,028]); week-end −1,618 [−3,604 ; +0,020] : ni retouche ni candidat. Un routeur qui améliore nettement le rappel des hausses peut simultanément détériorer la BA. Garder MAX/MIN comme témoins quand une nouvelle famille change fortement la proportion de prévisions haussières; les comparer sur les mêmes jours. Pas de variation de la partition ni de l’objectif. Voir [protocole](PROTOCOL.md) et [oracle du même couple](../20261212_valid_anchor_pair_oracle/REPORT.md).

Reproduction : précontrôle UTC local puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) à côté; empreinte de l’archive vérifiée.
