# Couverture PAXG : les cinq bougies rejetées n'expliquent pas tous les replis

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu des masques des [pilotes H1](../20261212_h1_paxg_trade_flow_freshness/REPORT.md) et [D1](../20261212_d1_paxg_flow_session/REPORT.md), 16 ZIP PAXG/USDT de [Binance Vision](https://github.com/binance/binance-public-data) épinglés, cinq lignes à estampilles hors convention, aucune corrigée par imputation. Comptage sur cibles BTC de 2021 uniquement.

| Motif exclusif du repli | H1 (8 760 cibles) | J+1 (365 cibles) |
|---|---:|---:|
| Heures absentes de l'archive, sans rejet présent | 157 | 7 |
| Au moins une heure rejetée, aucune heure absente | 52 | 1 |
| Au moins un rejet et une heure absente | 144 | 6 |
| Volume nul seul ou en combinaison détectée | 0 | 0 |
| **Total** | **353** | **14** |

Par fenêtre : à H1, **168** replis sont dus à la fenêtre actuelle seule, **168** au témoin retardé seul et **17** aux deux. À J+1 : 7, 7 et 0. Une bougie manquante ou rejetée affecte plus d'une origine parce que la fenêtre de 24 heures recouvre les mêmes données ; compter les trous et les replis séparément. Évaluer sans imposer de disponibilité aux témoins ajouterait 168 heures et 7 jours admissibles pour le flux actuel, **mais ferait perdre la comparaison appariée**. Aucun score n'est calculé sur ce support alternatif. Un futur essai peut rapporter masques actuels et intersection séparément avant de poser un verdict.

Rejouer depuis la racine des entrées gelées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. Aucun prix lu, aucun fit, aucun cas individuel ni accès à la réserve.