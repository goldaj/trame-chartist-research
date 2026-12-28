# Transfert H+1 de la grammaire haut/bas

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/764ebe92e2e1e7ca3a7de4c31b5bc2ac818f98b4/results/experiments/20261228_h1_envelope_deformation_parser/PROTOCOL.md). 16 SHA archives natives contrôlées, 8 749 TRAIN 2018, 1 453 +1 453 DEV. 15 625 suites synthétiques, 93 750 préfixes, 36 paires OHLC affine et réflexion, tests cap/N/non-flush. 9 fits,18 évaluations.

| Fenêtre | LAST | JOINT | FIXED | LAGLOW | COUNT | Fermetures DYN/FIXED/LAGLOW |
|---|---:|---:|---:|---:|---:|---|
| 2019AugSep | 54,907 % | 53,712 % | 53,211 % | 54,306 % | 53,856 % | 316/363/327 |
| 2019NovDec | 57,060 % | 56,519 % | 57,058 % | 56,166 % | 56,455 % | 334/363/328 |

DYN change 1 345 puis1 372 tokens JOINT vs FIXED, mais SYMBOL, NET, AGE reproduisent exactement LAST sur les 2 906 origines. JOINT53,712/56,519 % contre LAST54,907/57,060 %, −17/−8 bonnes réponses nettes. FIXED second presque même BA mais 104 décisions modifiées et solde net nul. LAGLOW et COUNT n'apportent pas de gain. Une syntaxe dynamique réelle n'est pas preuve d'information directionnelle exploitable. Pas de transfert du résultat local J1, aucun 60 % confirmé ni promotion, CUT non apparié, réserve fermée.

[Code](run.py) · [Métriques](metrics.json), sans observations individuelles, tables ni prédictions. Rejeu avec quatre répertoires natifs H1 comme précédents.
