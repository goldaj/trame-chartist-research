# VALID — Quel filtre sur les désaccords pourrait atteindre 60 % ?

Les [agrégats H1-763](https://github.com/goldaj/trame-chartist-research/blob/26112096ddad0684d9dfcf294c571522989a9676/results/experiments/20261213_valid_blindspot_vote_purity/metrics.json) permettent de fixer une exigence mesurable, sans nouveau fit. Soit G le poids des réparations disponibles, B celui des nouvelles erreurs potentielles, tous deux dans l’échelle de précision équilibrée du corpus complet. Un filtre qui retient une fraction r du bon poids et f du mauvais donne **BA(CUT) + rG − fB**. La frontière pour 60 % est donc r = (0,60 − BA(CUT) + fB) / G. Les fractions sont pondérées par classe, pas des proportions brutes de lignes.

| Ensemble fixé de votes opposés | Heures | Si on laisse passer 0 % du mauvais poids | 5 % | 10 % | 20 % |
|---|---:|---:|---:|---:|---:|
| Un seul | 3 863 | impossible | impossible | impossible | impossible |
| 1 à 3 | 7 007 | 55,94 % | 61,38 % | 66,82 % | 77,70 % |
| 2 ou plus | 4 779 | 81,68 % | 87,08 % | 92,48 % | impossible |
| Tous les désaccords | 8 642 | 45,28 % | 50,71 % | 56,13 % | 66,98 % |

Écarter les voix isolées pour paraître plus prudent supprime beaucoup de bonnes corrections : même une fuite de 20 % des mauvaises rend l'objectif inaccessible sur le menu à deux voix ou plus. Inversement ouvrir le menu ne fournit pas de filtre : la difficulté réelle est de séparer réparations et dégradations avant la clôture. Les valeurs sont des contraintes nécessaires calculées sur le lot de diagnostic, pas des attentes hors période. Le futur test doit décider son menu, son taux d'erreurs autorisé et sa source avant ajustement, vérifier les deux fractions hors plis et garder une confirmation indépendante. Ne pas apprendre ce filtre sur les mêmes résultats. Aucun score prédictif nouveau.

Reproduction : `G = sum(ceiling_gain)` et `B = sum(ceiling_gain - delta)` sur les catégories disjointes du tableau de source ; BA(CUT) = champ `cut`.
