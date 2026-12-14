# H+1 · Détecter la non-clôture tôt ne suffit pas pour prédire la direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 7 630 / 7 726 certificats sur 8 760 / 8 759 origines ; 7 467 / 7 554 arrivent avant expiration. Sur 2 121 / 2 196 cas certifiés, le signe du bilan du mot diffère entre le moment du certificat et l’expiration. Le nouveau token coupe effectivement plus tôt, sans preuve de gain.

| TRAIN 2017–19, BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Net au certificat | 56,783 % | 53,652 % |
| Net à l’expiration | 56,796 % | 53,802 % |
| Âge sans ordre | 56,810 % | 53,767 % |
| Dernier signe au certificat | 56,898 % | 53,655 % |
| Âge du certificat pile | 56,843 % | 53,836 % |

Le dernier signe en 2020 (76 réparations / 70 dommages) ne se maintient pas en 2021 (72/86), et la borne exploratoire 2020 est −0,098 point. L’âge seul monte de 0,0225 point en 2021 mais sa borne est −0,068 point, et le fit proche le fait passer sous CUT. Pas de promotion ni de réoptimisation sur 2020/21. UTC et invariance du préfixe vérifiés. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas individuel ni réserve.
