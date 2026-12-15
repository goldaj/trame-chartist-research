# VALID · Éloigner les bascules du seuil ne les rend pas plus justes

On ne retient que les désaccords où CUT **et** une alternative restent chacun de leur côté du seuil même si on bouge leurs probabilités dans deux sens opposés. Les marges sont en **points de probabilité**, pas en points de précision équilibrée. À presque 1 point de marge, l’oracle connaît encore assez de réponses pour atteindre **67,24 % en 2020 et 63,60 % en 2021**. Le vrai sélecteur qui suit l’alternative la plus éloignée du seuil ne dépasse CUT à aucun des quatre niveaux.

| Marge minimale (quantiles TRAIN) | Oracle 2020 / 2021 | Sélecteur causal 2020 / 2021 |
|---|---:|---:|
| 0,451 pp | 71,74 / 67,75 % | 56,36 / 53,34 % |
| 0,996 pp | 67,24 / 63,60 % | 56,59 / 53,50 % |
| 1,792 pp | 62,95 / 59,92 % | 56,56 / 53,75 % |
| 2,732 pp | 59,61 / 56,36 % | 56,80 / 53,79 % |
| CUT | — | 56,82 / 53,81 % |

Le filtre médian garde en 2021 1 791 désaccords. L'oracle 63,60 % est très près de la médiane des supports placebo de même taille et côté CUT par mois (63,62 %). Le sélecteur correspondant répare 278 décisions et en dégrade 305; Brier 0,248442 contre 0,248218 CUT. Plus loin du seuil, il reste moins de corrections disponibles et rien n'indique qu'elles soient mieux concentrées. Il ne faut pas utiliser la marge comme choix d'expert sur la seule foi de la solidité numérique du désaccord.

[Protocole](PROTOCOL.md) fixé au commit `c9d75d04b8f89586615aa3b60ab36c41167d67a4`. Quantiles fixés sans labels sur 11 664 désaccords TRAIN; mutation des labels sans effet, perturbations aux deux bornes vérifiées. 8 760 / 8 759 origines évaluées sans abstention. Sensibilité à une perturbation hypothétique, pas un intervalle de confiance des probabilités. Rejouer `python check.py <prédictions-CENSOR-épinglées.npz>`; [scores agrégés](metrics.json), [code](check.py). Réserve fermée.