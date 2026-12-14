# H+1 — L’accord de quatre années ne suffit pas à corriger CUT

Quatre têtes annuelles ajustées en 2013–16 sur un champ à la fois, puis évaluées sur les mêmes **8 758 heures** de 2021. Quand les quatre sont unanimes, leur probabilité moyenne remplace CUT ; sinon CUT est gardé. Tous les coefficients du couplage principal sont négatifs (−0,382 / −0,287 / −0,384 / −0,300), contrairement à l’instabilité du sens constatée au quotidien.

| Champ | Score à l’unanimité | Origines activées | Réparées / dégradées | Score du pool autonome |
|---|---:|---:|---:|---:|
| Couplage prix–volume | 51,682 % | 8 313 | 1 610 / 1 796 | 51,021 % |
| Volumes tournés | 51,053 % | 8 316 | 1 700 / 1 941 | 50,791 % |
| Temps seul | 52,665 % | 8 758 | 1 645 / 1 750 | 52,665 % |

CUT local : **53,808 %**. Le primaire reste en dessous même avec une pente stable et l’accord de quatre têtes (IC95 apparié descriptif −3,341 à −0,941 points). Trois voix au lieu de quatre ne changent rien dans le bras voulu ; l'accord des têtes n’identifie pas des corrections nettes. À garder comme test de qualification, pas comme preuve d’apport. Le score de Brier n’améliore pas CUT pour le primaire. Pas de promotion, réserve fermée, champs et cibles comparés sur mêmes origines.

Gel `1bca2f5c1c7feb5e05cb67fe990bf1953ce208d0`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2013.gz BITSTAMP_2014.gz BITSTAMP_2015.gz BITSTAMP_2016.gz BITSTAMP_2021.gz CUT_GELÉ.npz` (NumPy, scikit-learn). Aucune publication par cas.
