# D1-743 · BALLOTRICH — plus de contexte dans le même token, à coupe inchangée

Même grammaire de résolution des votes D1-741, mêmes **485 fragments clos** sur 1 826 jours. Au token de 5 champs, on ajoute 18 votes de détail, puis 9 ratios normalisés au moment de la clôture. Les votes de détail reconstruisent **485/485** cycles antérieurs et leurs gagnants après résolution, sans consulter la suite. Ils transportent donc une information vérifiable, ce qui ne veut pas dire qu'elle prévoit mieux J+1. Sur TRAIN long, les rangs de la matrice des champs sont **5, 15 et 22**, pour **5, 23 et 32** champs : tous les champs ne sont pas indépendants.

| Même MONITOR | TRAIN court | TRAIN long |
|---|---:|---:|
| TWIN | 54,521 % | 54,521 % |
| 5 champs | 54,970 % | 54,368 % |
| 23 champs, avec tous les votes | 54,165 % | 54,334 % |
| 32 champs, votes et ratios | 54,224 % | 54,055 % |
| 32 champs, extras décalés d’un jour | 54,826 % | 54,767 % |

La comparaison principale à découpage égal donne **−0,313 point** pour 32 champs contre 5 en TRAIN long (IC [−1,506 ; +0,832]). Le témoin à contenu retardé fait nominalement mieux que le contenu contemporain, donc pas de gain attribuable à l’enrichissement. La reconstruction et le score directionnel restent deux critères séparés. Toutes les clauses ouvertes conservent TWIN.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/ballotrich_d1_743.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ballotrich_d1_743.py d1_743/a`. Pas d'ordre, réserve fermée, pas de nouveau mécanisme de découpe.
