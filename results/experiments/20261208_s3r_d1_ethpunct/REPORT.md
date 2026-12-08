# D1-446 ETHPUNCT

Un préfixe ETH/BTC fait choisir entre couper au premier signe opposé ou au premier signe identique dans la lecture BTC. Sur 716 origines admissibles et 602 ajustées, 288 frontières changent par rapport au préfixe du jour précédent (47,84 %), avec 99,50 % de clauses closes contre 99,67 % ; le contraste tient surtout au moment de la clôture. Il change 28 directions face aux marges. La couverture n'est pas pleine : BTC 2017–21, ratio ETH/BTC 2020–21 seulement, repli TWIN.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Préfixe ETH/BTC réel | 54,114 % | 0,247672 |
| Préfixe retardé | 53,732 % | 0,247772 |
| Coupe fixe | 54,385 % | 0,247600 |
| Marges seules | 53,919 % | 0,247532 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, écart −0,407 point, IC95 apparié par mois [−1,360 ; +0,561]. Réel−retardé +0,381 [−0,085 ; +0,864]. La coupe transportée d'un autre actif est distincte sans faire mieux que la coupe fixe.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/ethpunct_d1.py). Plis mensuels, seuil et repli TWIN conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ethpunct_d1.py daily446/a` ; répéter avec `daily446/b` et comparer les fichiers.
