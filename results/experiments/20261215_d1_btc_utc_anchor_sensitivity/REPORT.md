# D1 · Décaler la clôture BTC de 8 h change 26 % des cibles journalières

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Deux jours de même durée sur Bitstamp BTC/USD M1 : 00 h→00 h UTC (cible TWIN intacte) et 08 h→08 h UTC (témoin). Sur 1 826 origines, deux bords temporels exclus, **1 824** paires ont les quatre valeurs et toutes les minutes dans l’union. Le signe reconstruit de minuit reproduit **1 824/1 824** labels TWIN archivés admissibles.

- **479/1 824 (26,26 %) des directions diffèrent**, malgré 981 vs 978 jours de hausse. Le désaccord est présent chaque année : 84/364 en 2017, 101/365 en 2018, 89/365 en 2019, 101/366 en 2020, 104/364 en 2021.
- Les fenêtres partagent un cœur de 16 heures. Parmi les 479 désaccords, 363 ont des bords de signes opposés. Les 896 cas où l’amplitude du cœur domine strictement chaque bord ne changent jamais de direction. Cette propriété est une conséquence de l’addition des log-rendements, pas une information exploitable avant la clôture.
- Ne pas comparer des BA calculées à 00 h et 08 h comme si elles portaient sur les mêmes réponses. Ici la couverture est complète et ne peut pas expliquer les désaccords. Cet audit ne propose pas de changer l’horloge de TRAME, ne dit pas laquelle est plus facile à prévoir et ne filtre pas les cibles après coup.

Garde UTC exécuté, aucun modèle ajusté. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix ou cas publié, aucune réserve.
