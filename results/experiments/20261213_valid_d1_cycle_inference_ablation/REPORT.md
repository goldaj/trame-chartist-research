# VALID · À modèle fixe, le courant J+1 corrige cinq décisions et en dégrade neuf

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/commit/4cfa7e082688374a537aebde764e6ed937d698a4) · [Code](check.py) · [Backtest source](../20261213_d1_cyclic_current/REPORT.md). Même TWIN, mêmes 1 826 jours, décision source reproduite pour chaque origine, deux rejeux identiques. Dans chaque pli, le modèle complet est appliqué aux observations originales puis aux mêmes observations avec le courant remplacé par sa moyenne TRAIN ; toutes les autres entrées et les coefficients restent fixes.

| Contraste | Corrigées / dégradées | Gain BA en points [IC mensuel apparié] |
|---|---:|---:|
| Courant observé contre courant neutralisé | 5 / 9 | −0,220 [−0,661 ; +0,184] |
| Courant neutralisé contre réajustement à colonnes réduites | 0 / 0 | 0,000 |
| Modèle réduit contre TWIN | 14 / 16 | −0,059 [−0,792 ; +0,589] |

Ici les différences de BA du bras complet face au modèle réduit se retrouvent intégralement en neutralisant le courant à coefficients fixes : **14 décisions seulement**, malgré 1 304 jours dont la valeur de courant diverge du témoin permuté. C’est une comparaison des décisions du modèle, pas une preuve d’effet causal sur le prix ; remplacer une colonne par sa moyenne peut fabriquer des combinaisons peu fréquentes. Le modèle neutralisé ne bat pas TWIN (54,461 % contre 54,521 %), et aucun candidat ne doit être promu sur cet audit. Aucun accès à la réserve ni export par origine.

Rejouer au même environnement que le backtest : `python /chemin/vers/check.py /chemin/vers/check-du-backtest.py a5e7f467cde7217f1e5093e19f360e636af9c753d4ecf31b36c3ca97bf4e6fe3`.
