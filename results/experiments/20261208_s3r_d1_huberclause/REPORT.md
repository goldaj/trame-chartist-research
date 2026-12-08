# D1-445 HUBERCLAUSE

Sur un token inchangé de quatre ratios, le décodeur de Huber réduit l'influence des grands résidus déjà connus de TRAIN. En moyenne par pli, le seuil 0,40 réduit 79,23 % des poids et 0,15 en réduit 95,84 %. Le bras primaire change 307 directions contre perte quadratique à architecture et régularisation identiques.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Huber 0,40 | 51,275 % | 0,250277 |
| Huber 0,15 | 50,716 % | 0,256536 |
| Quadratique apparié | 53,241 % | 0,248072 |
| Ridge de travail | 52,868 % | 0,247958 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, écart −3,246 points, IC95 apparié par mois [−5,713 ; −0,844]. Huber−quadratique −1,966 [−3,559 ; −0,199]. Réduire les grands écarts sur des labels binaires ne traite pas nécessairement du bruit : cela peut affaiblir des corrections légitimes du repère. La fixture montre bien une réduction d'influence, pas une amélioration de marché.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/huberclause_d1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli TWIN conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/huberclause_d1.py daily445/a` ; répéter avec `daily445/b` et comparer les fichiers.
