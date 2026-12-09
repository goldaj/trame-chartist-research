# D1-741 · BALLOTRESOLVE — attendre qu’un classement contradictoire se résolve

Trois critères votent sur trois heures voisines : rendement signé, trajet minute, volume. Parfois aucune heure ne domine car A bat B, B bat C et C bat A. À l’heure suivante, on ne coupe que si l’ordre devient complet et qu’une heure déjà présente gagne. La règle ferme dans **485 jours sur 1 826 (26,56 %)**, contre **820** si le premier cycle suffit. Le délai moyen passe ainsi de 12,00 à **13,56 h**. TWIN reste intact sur tous les fragments ouverts.

| Même MONITOR, 1 826 jours | Direction J+1 équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Résoudre le cycle, minute, TRAIN long | 54,368 % |
| Résoudre le cycle, minute, TRAIN court | 54,970 % |
| Premier cycle, TRAIN long | 54,046 % |
| Résoudre avec plage H1, TRAIN long | 53,843 % |
| Résoudre avec trajet minute de la veille, TRAIN long | 53,190 % |

Le bras court dépasse nominalement TWIN de **+0,449 point**, mais l’IC descriptif [−0,671 ; +1,542] ne confirme pas de gain. Le bras long atteint **−0,153 point** contre TWIN (IC [−0,851 ; +0,525]) et l’écart long−court de **−0,602 point** est incertain. L’expérience établit une manière différente de délimiter le motif, pas un nouveau repère.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/ballotresolve_d1_741.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ballotresolve_d1_741.py d1_741/a`. Or prévu sur support apparié, réserve fermée, aucun ordre.
