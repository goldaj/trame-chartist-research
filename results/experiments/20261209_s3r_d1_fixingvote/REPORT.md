# D1-770 · FIXINGVOTE

**53,909 %, contre 55,062 % pour TWIN, sur les mêmes 1 095 jours**. Le token ferme quand deux façons d'agréger les prix minute depuis le début de l'heure se retrouvent de côtés opposés de son prix d'ouverture. La fenêtre londonienne inspirée du [BRR décrit par CME](https://www.cmegroup.com/market-regulation/rule-filings/2021/4/21-155.pdf#page=6) ne donne aucun gain : −1,153 point (IC 95 % par blocs mois [−3,932 ; +1,333]), 140 décisions modifiées. L'échantillon de prévision ne contient pas les années apportées à TRAIN.

| Même support | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| 16 h Londres, premier désaccord | 396 | 53,909 % |
| 16 h UTC, premier désaccord | 419 | 54,596 % |
| 14 h Londres, premier désaccord | 389 | 53,304 % |
| 16 h Londres, comparaison à la clôture seulement | 66 | 54,413 % |
| TWIN | — | 55,062 % |

L’horloge change effectivement la fenêtre pour **636 jours** (58,1 %). Le désaccord disparaît souvent ou se déplace avant la fin : la coupe dynamique se produit sur 36,2 % des jours contre 6,0 % à l’instant final. On ne mesure pas un effet causal du benchmark. Le score complet avec TWIN inchangé hors support est 53,826 % contre 54,521 %. À fenêtre fixe, prolonger TRAIN de 345 à 727 jours améliore le candidat nominalement de 0,623 point sur le support, sans gain établi contre le repère.

**Proxy Bitstamp seulement, pas une reconstruction du BRR**, qui utilise des transactions individuelles et des places constituantes. [Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/fixingvote_d1_770.py). Deux relectures identiques, métriques et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/fixingvote_d1_770.py local_fixingvote
```
