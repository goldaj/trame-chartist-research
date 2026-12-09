# D1-749 · RECIPROCALECHO

**Pas d’amélioration de la direction à J+1.** Une heure close choisit parmi le passé une voisine à la fois selon son déplacement relatif à l’effort parcouru et selon le temps relatif passé au-dessus de l’ouverture. Il faut que cette voisine la choisisse à son tour selon le deuxième critère, avec l’information désormais connue. La ponctuation se fait à l’heure de constat, sans réécriture. Une fixture fait fermer à la quatrième heure, une autre conserve le même choix mais casse la réciprocité et reste ouverte ; les suffixes futurs n’affectent pas le token fermé.

Support identique de **1 826 jours** MONITOR 2017–21 ; TRAIN court **705 jours** (2015–16), long **1 433 jours** (2013–16). L’expression principale ferme sur **1 730 jours (94,74 %)** au bout de 6,34 h en moyenne, contre 1 809 jours et 5,52 h sans réciprocité.

| Variante | Jours fermés | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Réciproque minute | 1730 | 53,851 % | 53,911 % |
| Réciproque 5 minutes | 1684 | 53,860 % | 53,877 % |
| Résidence décalée vers l’heure passée | 1440 | 54,097 % | 53,927 % |
| Sans réciprocité | 1809 | 53,885 % | 53,546 % |

M1 long change **70 décisions** et cède **0,610 point** à TWIN (IC apparié par mois 95 % [−1,619 ; +0,390] point). Il est meilleur que la version non réciproque avec TRAIN long, mais pas que la résidence déjà décalée d’une heure. Plus de TRAIN améliore nominalement cette grammaire de 0,059 point, sans gain face à TWIN. Les fenêtres du contrôle décalé ont une heure candidate de moins. Voir les [métriques](metrics.json) pour le Brier et les comparaisons par mois. Réserve 2022–26 fermée ; aucun ordre. Or non testé ici.

[Protocole préalable](PROTOCOL.md), [code](../../../research/token_grammar/reciprocalecho_d1_749.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/reciprocalecho_d1_749.py <sortie>`. Deux exécutions donnent le même agrégat et la même archive privée de prédictions à l’octet ; aucun prix ou résultat individuel n’est publié.
