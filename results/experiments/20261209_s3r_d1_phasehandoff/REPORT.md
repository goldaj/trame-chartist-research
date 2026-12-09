# D1-748 · PHASEHANDOFF — le rôle des minutes paires et impaires bascule

Les deux séries de minutes votent chacune sur le sens de l’heure. Une heure est polarisée si une seule voix minute confirme la clôture H1 et l’autre la contredit. On ferme lorsque, à l’heure suivante, les deux voix restent opposées mais que celle qui confirme la clôture a changé. La clause ferme dans **1 634 jours sur 1 826 (89,49 %)** ; en moyenne à **8,86 h**. La première polarisation seule est plus tôt (2,16 h) et ferme sur tous les jours.

| Même MONITOR, TRAIN long | Direction J+1 équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Relais pair/impair | 53,402 % |
| Première polarisation | 53,673 % |
| Deux demi-heures contiguës | 53,571 % |
| Une voix provenant de la veille | 54,139 % |

Le relais strict est **−1,118 point** sous TWIN (IC mensuel [−2,866 ; +0,625]), avec 268 décisions modifiées. Avec TRAIN plus long, 53,402 % contre 53,631 % en court, pas de gain. Même le témoin le plus proche n’atteint pas TWIN ; la différence intéressante est une autre frontière observable, pas une nouvelle capacité de prévision. TWIN reste intact lorsque la clause est ouverte.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/phasehandoff_d1_748.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/phasehandoff_d1_748.py d1_748/a`. Or prévu sur support apparié, réserve fermée, aucun ordre.
