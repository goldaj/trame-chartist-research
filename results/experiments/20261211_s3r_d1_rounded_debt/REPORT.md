# D1-1170 · Dette d’arrondi à J+1

**53,716 %** contre **54,521 %** TWIN sur les **1 826 jours** : −0,805 point, IC95 % apparié mensuel [−2,040 ; +0,397]. La durée seule fait mieux (53,758 %). TRAIN court 53,868 %, étendu 54,105 % : toujours sous TWIN. 668 fermetures (36,58 %) : 241 à 4, 231 à 6 et 196 à 8. TRAIN long 507, court 278, étendu 618.

La variante qui n’ajuste que lorsque la règle ferme atteint **54,961 %** sur le lot complet ; même score en retirant le pic de dette, histogramme sur le même masque 54,860 %. Écart exploratoire de +0,441 point sur TWIN, pas de promotion.

Port de H1-1271, ne compte pas comme nouvelle grammaire. Précontrôle UTC sur trois dates et absence de fuite passé, deux exécutions identiques, `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/rounded_debt_d1_1170.py sortie`. Réserve intacte. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/rounded_debt_d1_1170.py).
