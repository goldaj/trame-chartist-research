# D1-362 · SUTUREVENUE : des épisodes plus longs, une prévision moins bonne

Deux places sont dites séparées quand leurs fourchettes se recouvrent à moins de 65 % de l’union, puis réunies à 85 %. En exigeant ce retour plus strict, la grammaire ne ferme que 736 épisodes contre 1 491 au seuil unique. Elle laisse un épisode ouvert pour 485 des 1 430 jours ajustés, âge moyen 7,53 h, contre 339 et 4,32 h au seuil unique.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Deux seuils | 53,369 % | 0,247837 |
| Seuil unique | 54,504 % | 0,247677 |
| Deux seuils, ordre permuté | 54,411 % | 0,247851 |
| Marges simples | 54,826 % | 0,247706 |

La coupe dynamique perd −1,152 point contre TWIN (IC descriptif [−2,536 ; +0,173]) et −1,457 contre les marges sur le même masque (IC [−2,539 ; −0,395]). Le point nominal des marges est un témoin historique et non une confirmation indépendante. L’information utile, s’il en reste, n’est pas montrée par le prolongement de l’épisode.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/suturevenue_d1.py), [agrégats](metrics.json). Deux répliques identiques ; prolongation contrôlée sans clôture future, horloge et échelle vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/suturevenue_d1.py daily362/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
