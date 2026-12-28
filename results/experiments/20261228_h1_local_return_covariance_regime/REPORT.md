# Transfert H+1 du régime local de covariance

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/56bb654db2885b2b5188670eafdb68c4ef303fd5/results/experiments/20261228_h1_local_return_covariance_regime/PROTOCOL.md). 16 SHA natives contrôlées, 8 726 TRAIN, 1 430 +1 430 DEV. 31 250 fixtures exactes deux retards, invariances et cas constant vérifiés. 7 fits,18 évaluations/rejeux (dont deux règles directes sans fit par fenêtre).

| Fenêtre | LAST | MAG / SIGN / RAW / BOTH / PERM / LAG | DIRECT | DIRECT-SIGN |
|---|---:|---:|---:|---:|
| 2019AugSep | 55,122 % | 55,122 % | 50,703 % | 52,591 % |
| 2019NovDec | 56,861 % | 56,861 % | 53,649 % | 54,613 % |

**Les six dictionnaires enrichis reproduisent exactement les 2 860 décisions LAST** malgré 545/326 différences de tokens MAG vs SIGN, 660/709 vs PERM et108/68 vs LAG. Les états covariance cov1/cov2 (--,-+,+-,++) sont 408/304/509/209 puis560/486/259/125. Utiliser mécaniquement le signe de covariance pour persister au lieu d'inverser modifie 718/384 décisions DIRECT et perd 62/46 bonnes réponses nettes. DIRECT-SIGN change311/266 décisions et perd35/32 bonnes réponses nettes. La dépendance locale ne permet pas de choisir le bon sens futur avec ces règles. 

Aucun transfert, aucun 60 % confirmé indépendamment, réserve fermée, CUT non apparié. [Code](run.py) · [Métriques](metrics.json), sans observations individuelles, tables ni prédictions. Rejeu avec quatre répertoires natifs H1 déjà épinglés.
