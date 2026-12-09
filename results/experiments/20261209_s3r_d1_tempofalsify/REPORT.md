# D1-734 · TEMPOFALSIFY — fermer quand aucun des quatre tempos ne tient

Au début de chaque fenêtre, quatre rythmes peuvent expliquer les signes horaires : répétition tous les 2, 3, 4 ou 5 symboles. On écarte chaque rythme à la première contradiction au lieu de choisir le meilleur après coup. On coupe dès que le dernier rythme est écarté, une fois six heures écoulées au moins. En minute, chaque signe horaire provient du vote des mouvements minute clos. Le fragment se ferme dans les 1 826 fenêtres MONITOR, en moyenne après **7,16 h** ; avec droit à un contretemps par rythme, **9,28 h**.

| Même MONITOR, 1 826 jours | Direction J+1 équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Minute stricte, TRAIN 2013–16 | 52,275 % |
| Minute stricte, TRAIN 2015–16 | 53,418 % |
| Minute avec un contretemps, TRAIN long | 52,580 % |
| Signes H1 stricts, TRAIN long | 53,682 % |
| Heure fixe, TRAIN long | 53,038 % |
| Coupe minute sur lecture de la veille, TRAIN long | 54,199 % |

Sur 1 433 jours d’entraînement au lieu de 705, la coupe stricte ne gagne pas : **−1,143 point** de long à court (IC mensuel [−2,657 ; +0,396]). Contre TWIN, **−2,246 points** (IC [−3,609 ; −0,920]) : cette version est écartée. La coupe capte la rapidité avec laquelle un motif local est contredit, pas une preuve d’absence de rythmes de marché. Ici, permettre un seul contretemps ne corrige pas la perte.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/tempofalsify_d1_734.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tempofalsify_d1_734.py d1_734/a`. Or prévu sur support apparié après première cote, aucun ordre ni réserve 2022–26.
