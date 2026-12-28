# Transfert H+1 de l'horloge d'information

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/6ad523f87d6edc02e081de3b0d10d5b64b2ce609/results/experiments/20261228_h1_information_clock_parser/PROTOCOL.md). 16 SHA natives contrôlées. 2 158 paires de calibrage janvier–mars 2018, 6 579 origines TRAIN avril–décembre après amorçage, 1 443 + 1 443 DEV 2019. 256 fixtures/2 048 préfixes, cas cap et non-flush vérifiés. 9 fits,18 évaluations.

| Fenêtre | LAST | JOINT | FIXED | IID | REVERSE | Fermetures INFO/FIXED/IID/REVERSE |
|---|---:|---:|---:|---:|---:|---|
| 2019AugSep | 55,099 % | 55,227 % | 55,099 % | 55,099 % | 54,900 % | 330/361/361/340 |
| 2019NovDec | 56,902 % | 56,684 % | 56,902 % | 56,902 % | 55,725 % | 327/361/361/343 |

AGE, LEN, NET, FIXED et IID reproduisent exactement les 2 886 décisions LAST. JOINT modifie 28 puis 33 décisions, deux bonnes réponses nettes supplémentaires puis trois perdues ; bornes −0,491 et −0,831 point. 1 026 puis 1 076 tokens JOINT diffèrent de FIXED, preuve d'une segmentation différente, pas d'un gain. INFO-LAG diffère du joint lors des 330 et 327 fermetures (âge recalculé), mais dégrade la direction. Le dictionnaire d'horloge est gelé avant l'apprentissage du décodeur; aucun réajustement en DEV.

Pas de transport et aucun 60 % confirmé, réserve fermée, CUT non apparié. [Code](run.py) · [Métriques](metrics.json), sans dictionnaire ajusté, données individuelles ni vecteurs. Rejeu `python run.py <2018-H1-Q1Q2> <2018-H1-Q3> <2018-H1-Q4> <2019-H1-4months>`.
