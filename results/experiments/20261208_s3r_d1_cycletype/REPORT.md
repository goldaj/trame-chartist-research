# D1-373 · CYCLETYPE : les cycles de majorité ne changent pas la précision utile

Rendement, volume et position de clôture comparent les heures d’une même clause. Quand leurs votes forment A>B, B>C et C>A, le token encode cette contradiction au lieu de choisir un classement unique. Cela arrive dans 296 des 27 296 triplets observés (1,08 %), dans 238 fenêtres ajustables sur 1 706 (13,95 %). Avec le volume permuté, les cycles sont plus fréquents : 336 (1,23 %).

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| CYCLETYPE | 52,902 % | 0,247790 |
| Volume permuté | 52,741 % | 0,247809 |
| Marges et victoires sans cycle | 52,842 % | 0,247776 |

Le signal n’améliore pas la direction par rapport aux victoires sans cycle (+0,059 point, IC apparié mensuel [−0,458 ; +0,619]) et reste derrière TWIN (−1,619 point, IC [−2,874 ; −0,335]). Pas de preuve qu’un tournoi sans classement soit utile en prévision à un jour.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/cycletype_d1.py), [agrégats](metrics.json). Deux répliques identiques ; exemple cyclique, classement transitif, égalités et coupe ouverte testés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/cycletype_d1.py daily373/a`. Réserve fermée ; pas de sortie par origine.
