# VALID · La courbure des têtes de trajet ne donne pas une meilleure direction

La [tête à quatre classes](../20261215_d1_path_auxiliary_labels/REPORT.md) peut introduire des log-cotes non linéaires après marginalisation. On en apprend, **uniquement sur les prédictions TRAIN**, une approximation affine avec les mêmes variables ; on compare cette projection sur le TEST sans changer les têtes ni le seuil TWIN. La tête binaire est reproduite à **2 × 10⁻¹⁵** près en log-cotes, sans changement de décision.

| Tête | 2020 exacte / affine | Décisions modifiées | 2021 exacte / affine | Décisions modifiées |
| --- | ---: | ---: | ---: | ---: |
| Première moitié auxiliaire | 57,705 / 57,468 % | 1 | 54,750 / 55,298 % | 8 |
| Seconde moitié auxiliaire | 56,909 / 57,705 % | 3 | 54,790 / 55,017 % | 9 |
| Témoin permuté | 56,909 / 57,231 % | 1 | 55,017 / 55,017 % | 4 |

Pour la première moitié, l’écart typique non linéaire en log-cotes est **0,024 puis 0,026**. La courbure ne se traduit pas par un gain directionnel reproduit : la supprimer retranche un bon choix en 2020 et améliore le point estimé en 2021 sans écart établi (IC95 affine moins exact [−1,091 ; +2,213] points). Pour la seconde moitié la projection fait aussi mieux en estimation centrale les deux années ; cela ne met pas en évidence un avantage du trajet auxiliaire. En 2021 toutes ces variantes restent sous TWIN 55,698 %. Le [certificat synthétique](../20261215_gram_auxiliary_softmax_factor/REPORT.md) est une propriété de représentation, pas une preuve de performance.

Rejouer au checkout avec `PYTHONPATH=. python check.py <pilote auxiliaire épinglé>`. Aucune réserve ni données individuelles exportées.