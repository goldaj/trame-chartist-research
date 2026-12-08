# H1-466 · WEEKTRANSFER : transférer une grammaire entre semaine et week-end ne l’améliore pas

Les modèles lisent les mêmes liens entre bougies de PARENTPATH. Les jeux d’apprentissage ont le même effectif et le même nombre de cas à chaque heure UTC, de 409 à 12 289 observations dans chaque bras selon le pli. La comparaison porte sur les types de jour de l’origine ; elle n’efface pas leur différence de dates historiques ni les fenêtres à cheval sur deux jours.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Appris dans l’autre type de jour | 55,593 % | 0,245633 |
| Appris dans le même type | 55,599 % | 0,245588 |
| Pool mixte de même taille | 55,513 % | 0,245594 |

L’écart entre transfert et apprentissage dans son propre type est −0,006 point (IC apparié mensuel [−0,179 ; +0,159]). Le transfert est nominalement meilleur le week-end (55,917 % contre 55,837 % dans le même type) mais moins bon en semaine (55,466 % contre 55,507 %), et ne dépasse CUT dans aucun des deux. Les écarts descriptifs ne justifient pas de commuter la grammaire au week-end.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/weektransfer_h1.py), [agrégats](metrics.json). Deux répliques identiques ; passage du week-end UTC, tailles et fréquences horaires, labels futurs et garde vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/weektransfer_h1.py exotic466/a`. Réserve fermée ; pas de sortie par origine.
