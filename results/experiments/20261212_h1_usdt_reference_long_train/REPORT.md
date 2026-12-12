# H+1 — 1 084 fixings d'entraînement USDt ne battent pas le témoin calendrier

[Protocole](PROTOCOL.md) f1c6bb2. Précontrôle UTC et garde de préfixe réussis. TRAIN court : 1 937 heures / 81 fixings ; long : 26 009 heures / 1 084 fixings. Les heures d'un même fixing ne sont pas indépendantes. Les bras sont appariés par **origine** et non par date cible ; 2020 n'est pas le calendrier intégral. Tous les points des lots ont le support requis.

| Origines | CUT | Joint long | Calendrier long | Retard 7 j long | Joint court |
|---|---:|---:|---:|---:|---:|
| 2020 : 8 760 h, 367 fixings | 56,819 % | 56,956 % | 56,945 % | 56,830 % | non applicable |
| 2021 : 8 759 h, 366 fixings | 53,813 % | 53,738 % | 53,757 % | 53,778 % | 53,706 % |

2020 : **+0,137 point** face à CUT (22 corrections, 11 nouvelles erreurs), mais **+0,011 point** face au calendrier seulement, IC hebdomadaire 95 % **[−0,145 ; +0,158]**. Brier joint 0,244254 contre CUT 0,244248 et calendrier 0,244218. 2021 : −0,075 point face à CUT (12/19), +0,032 face au court, IC **[−0,195 ; +0,255]**. L'avantage 2020 ne se reproduit pas en 2021 et ne lui est pas attribuable : pas de candidat retenu. [Résultat J+1 distinct](../20261212_d1_usdt_reference_long_train/REPORT.md).

Commande `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/check.py` depuis la racine des archives BTC ; les deux JSON USDt épinglés sont dans le cache voisin documenté. Source agrégée, dépendance possible aux paires BTC, retard conservateur non synonyme de disponibilité prouvée. Aucun prix brut ni prédiction publiée ; réserve fermée.
