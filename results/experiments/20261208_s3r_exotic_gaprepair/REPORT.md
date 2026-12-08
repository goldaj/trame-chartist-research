# H1-465 · GAPREPAIR : le retour en mèche ne rend pas les écarts plus prédictifs

Dans les fenêtres horaires qui se chevauchent, 12 200 positions sur 688 896 (1,77 %) présentent un écart d’ouverture d’au moins un quart de la fourchette de référence. Sur ces écarts, 42,0 % sont comblés à la clôture, 43,9 % sont seulement touchés et 14,2 % restent intacts (arrondis). Ce sont des occurrences dans des fenêtres répétées, pas 12 200 événements indépendants. Avec les écarts permutés, seuls 29,3 % se classent comme comblés, ce qui distingue bien la structure originale.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Retour mèche / clôture | 55,470 % | 0,245642 |
| Clôture seule | 55,473 % | 0,245643 |
| Écarts permutés | 55,464 % | 0,245641 |
| Marges simples | 55,464 % | 0,245643 |

La distinction de la mèche ne bat pas le témoin clôture seule (−0,0025 point ; IC apparié mensuel [−0,014 ; +0,009]). L’écart à CUT est −0,244 point (IC [−0,370 ; −0,122]). Pas de preuve qu’un écart comblé ou simplement touché donne ici un avantage directionnel.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/gaprepair_h1.py), [agrégats](metrics.json). Deux répliques identiques ; trois états, horizon, niveaux et échelle vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gaprepair_h1.py exotic465/a`. Réserve fermée ; pas de sortie par origine.
