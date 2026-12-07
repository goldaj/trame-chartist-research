# D1-190 FEEDBACK — la mémoire des erreurs du modèle

[Protocole](../../../research/s3r_d1/PROTOCOL_190_FEEDBACK.md) · [Code](../../../research/s3r_d1/feedback_d1_190.py) · [Métriques](metrics.json)

Quatre moyennes de résidus signés des prévisions TWIN résolues, sur 7 et 28 jours et de part et d'autre du prior observé. Les résultats servent seulement à partir d'un jour après leur clôture. 1 826 dates UTC Bitstamp 2017–21 ; 1 790 jours admissibles, 1 675 ajustés après minimum TRAIN.

| Variante | Exactitude équilibrée | Brier | Décisions changées |
|---|---:|---:|---:|
| TWIN | 54,52 % | 0,247736 | 0 |
| Mémoire des résidus | 53,95 % | 0,248435 | 231 |
| Résidus contre le prior | 53,80 % | 0,248431 | 232 |
| Mémoire décalée de sept jours | 53,43 % | 0,247784 | 254 |

Écart −0,57 point contre TWIN, intervalle 95 % apparié [−2,27 ; +1,17] points et 22 mois gagnés sur 55. Aucun gain robuste face aux témoins. 12,75 % du poids équilibré changé ; même toutes ces décisions corrigées sans nouvelle faute, cela ne suffirait pas pour 70 %. Pas d'élargissement.

Fixture horloge, strate vide et trous ; aucun effet des résultats encore non admissibles. Deux replays exacts, métriques et prédictions privées. Aucune réserve 2022–26 ni PnL. Rejouer avec TWIN38 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_d1.feedback_d1_190 --out daily190`.
