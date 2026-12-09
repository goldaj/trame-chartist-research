# H1-876 · GAPMETER

Le rendement net se décompose exactement entre mouvement à l’intérieur des bougies négociées et **jointures** entre la clôture d’une bougie négociée et l’ouverture de la suivante. En M1, les jointures prennent le dessus sur les corps opposés dans **24 039 heures sur 43 800 (54,9 %)**. La coupe change 234 décisions et donne **55,668 %** contre **CUT 55,714 %** (−0,046 point, IC 95 % par blocs mois [−0,106 ; +0,014]).

| Coupe | Émissions | Médiane après début | Direction, TRAIN long |
|---|---:|---:|---:|
| Jointures prennent le dessus M1 | 24 039 | 10 min | 55,668 % |
| Corps prennent le dessus M1 | 22 110 | 11 min | 55,697 % |
| Simple désaccord M1 | 43 076 | 3 min | 55,662 % |
| Jointures prennent le dessus M5 | 5 462 | 25 min | 55,712 % |
| CUT | — | — | 55,714 % |

À la coupe M1, les jointures représentent une part médiane de 57,3 % de la somme des deux amplitudes cumulées. Cette part se rapporte à deux composantes opposées et ne signifie pas que 57,3 % du prix s’est formé hors transaction. Passer de 8 738 à 16 350 clauses TRAIN donne +0,020 point nominal (IC [−0,039 ; +0,081]). Les jointures prises séparément ne démontrent ni gain ni explication causale de H1-874, et les M5 incorporent certaines jointures de M1 dans leurs corps.

[Protocole](PROTOCOL.md) prépublié (`7f00c89c97d330078be94f7ccc756b5cf9420cdf`), [code et fixtures](../../../research/token_grammar/gapmeter_h1_876.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`ba7087ff294e708f4f00262e70111594207daf13ade5bec0e31999d30e5625c6`) et des sorties privées (`7627062c870a4d2bc15a9b335bf8617a67992b3527b4b30df092924b1583c09a`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.gapmeter_h1_876 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
