# H1-946 · FORMCUBE avant clôture : couverture complète, pas d’amélioration directionnelle

On lit sept bougies déjà closes et on compte les continuations **hypothétiques** admissibles, sans lire les bougies suivantes. Le modèle apprend ce que ces nombres ajoutent, au-delà de leur moyenne pour toutes les permutations de même composition et extrémités. **43 800 origines** couvertes ; **9 944** préfixes (22,70 %) disposent d’au moins une continuation. Aucun filtrage de la prédiction sur ce sous-groupe.

| Variante | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Écart des continuations à la moyenne, TRAIN long | 55,653 % |
| Même règle, TRAIN court | 55,563 % |
| Composition et extrémités seules, TRAIN long | 55,701 % |
| Composition + moyenne des continuations, TRAIN long | 55,668 % |
| Intérieur permuté à composition et extrémités égales | 55,728 % |

Le long corrige 280 décisions et en dégrade 305 : Δ −0,061 point contre CUT, IC [−0,172 ; +0,046]. Brier 0,245647 contre 0,245642. Les champs ouverts suppriment la limite de couverture de FORMCUBE fermé, mais l’ordre réel n’apporte pas un gain ici. Le témoin permuté ne prouve rien de prédictif ; aucun choix après lecture des scores. Pas de nouvelle règle de segmentation, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/formopen_h1_946.py) · [Agrégats](metrics.json). Deux sorties CPU identiques. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/formopen_h1_946.py out/formopen`.
