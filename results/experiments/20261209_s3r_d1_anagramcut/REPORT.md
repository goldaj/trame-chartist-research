# D1-732 · ANAGRAMCUT : même inventaire de symboles, ordre différent

Un fragment reçoit sa frontière dès que les deux mots adjacents ont exactement les mêmes effectifs de hausses, baisses et neutres, mais pas le même ordre. Par exemple `++- / +-+` ferme à la sixième heure, contrairement à `++- / ++-`. On fige cette clôture dès qu’elle est observable. La lecture minute fabrique chaque symbole horaire par vote des mouvements minute déjà clos ; le témoin natif prend le mouvement de clôture H1. L’ordre ne change pas la couverture générale de beaucoup : 1 803 jours ferment (98,74 %), contre 1 813 (99,29 %) si l’on autorise la répétition exacte. Il retarde la frontière en moyenne de 0,72 h (10,22 h contre 9,50 h) sur leurs fermetures respectives, pas une comparaison appariée de délais.

| Même MONITOR, 1 826 jours | Direction J+1 équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Anagramme minute, TRAIN 2013–16 | 54,013 % |
| Anagramme minute, TRAIN 2015–16 | 53,021 % |
| Répétition exacte autorisée, TRAIN long | 54,301 % |
| Anagramme en signes H1 directs, TRAIN long | 53,808 % |
| Heure fixe, TRAIN long | 53,097 % |
| Anagramme sur la lecture de la veille, TRAIN long | 53,004 % |

TRAIN long : 1 433 jours admissibles contre 705. Gain nominal du TRAIN long sur court de **+0,992 point** (IC mensuel [−0,659 ; +2,600]), mais **−0,508 point** contre TWIN (IC [−2,421 ; +1,392]) : ni effet établi de l’ancienneté, ni nouveau repère. Autoriser la simple répétition fait nominalement mieux. Les 319 décisions modifiées contre TWIN ne sont pas 319 corrections.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/anagramcut_d1_732.py), [agrégats](metrics.json). Deux répliques identiques métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/anagramcut_d1_732.py d1_732/a`. Pas d'or minute disponible sur l'ensemble de la période, pas de réserve 2022–26 ni d'ordre.
