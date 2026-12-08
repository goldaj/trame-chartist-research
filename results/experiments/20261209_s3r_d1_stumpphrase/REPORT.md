# D1-645 STUMPPHRASE : quatre règles de seuil ne battent pas TWIN
| Représentation | Boosting de souches | Ridge |
|---|---:|---:|
| Ordre conservé | 52,294 % | 53,054 % |
| Inventaire trié | 53,683 % | 53,927 % |
| TWIN sans correction | 54,521 % | 54,521 % |

Capacité tenue fixe : 4 stages dans tous les plis. Le candidat principal à 52,294 % produit 103 corrections et 132 dégradations ; écart TWIN −2,227 points (IC 95 % apparié [−4,012 ; −0,286]). Face à Ridge sur la même représentation, −0,761 point [−2,387 ; +0,905] ; on ne sépare donc pas un effet stable du décodeur à information identique. Ce micro-modèle ne teste pas toutes les forêts ou architectures non bayésiennes.
[Protocole avant analyse](PROTOCOL.md) · [Code](../../../research/token_grammar/stumpphrase_d1.py) · [Métriques](metrics.json). Deux reproductions identiques (0,89 et 1,01 s). `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/stumpphrase_d1.py OUT`. Pas d'accès à la réserve ni de prix ou prévision individuelle publiés.
