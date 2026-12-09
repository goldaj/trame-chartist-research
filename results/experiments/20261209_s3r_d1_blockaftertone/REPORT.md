# D1-686 · BLOCKAFTERTONE — les gaps de blocs ne se combinent pas utilement au prix

Les 48 gaps d'arrivées observées sont appariés au prix horaire **déjà clôturé** avant chaque bloc. La rotation change les champs d'interaction sur les 384 jours ajustés et les décisions sur 54 jours. Les épisodes sont regroupés par jour et époque, pas assimilés à 48 tests indépendants par jour.

| Variante | Sur les mêmes 384 jours | Sur 1 826 jours avec repli |
|---|---:|---:|
| TWIN | 57,911 % | 54,521 % |
| Couplage prix–gap observé | 53,300 % | 53,554 % |
| Gaps tournés de 11 positions | 51,858 % | 53,249 % |
| Marges seules | 54,611 % | 53,826 % |

41 corrections, 58 dégradations ; −4,611 points sur support commun (IC 95 % par mois **[−9,462 ; +0,369]**). Le léger avantage brut sur le témoin tourné ne dépasse pas le témoin de marges. Brier apparié : 0,247221 contre 0,245862 pour TWIN. 495 origines couvertes, 13 mois et 29 époques représentées parmi les 384 ajustables ; la couverture ne permet pas de généraliser la comparaison à toute la période.

Fixtures sur heure exacte, trou de prix/hauteur et changement futur ; le premier essai a corrigé une fixture qui modifiait en fait une heure autorisée dans l'une de ses deux origines, sans changement du calcul. Deux replays privés/agrégés finaux identiques, premier 0,923 s CPU mural. Source de D1-665 épinglée ; aucun nouvel accès à la réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.blockaftertone_d1_686 --out daily686/a --cache exotic393/private/tape.csv
python -m research.token_grammar.blockaftertone_d1_686 --out daily686/b --cache exotic393/private/tape.csv
cmp daily686/{a,b}/metrics.json
cmp daily686/{a,b}/private_predictions.npz
```
