# Transfert H+1 de la frontière prix/volume signé

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/9183028598b061acbeb2efb6e8012edbb78cd952/results/experiments/20261228_h1_signed_volume_discordance_boundary/PROTOCOL.md). 32 768 fixtures, 163 840 préfixes, 16 SHA256 d'archives natives vérifiés. 8 749 TRAIN 2018, deux fenêtres 1 453 DEV, 9 fits,18 évaluations. Aucune nouvelle source ou réserve.

| Fenêtre | LAST | JOINT | FIXED | UNIT | LAG | Fermetures DYN/FIXED/UNIT/LAG |
|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,907 % | 54,584 % | 54,877 % | 55,581 % | 54,112 % | 264/363/231/315 |
| 2019NovDec | 57,060 % | 56,756 % | 56,906 % | 56,824 % | 56,072 % | 275/363/228/329 |

PRICE, PRESS, AGE et JOINT-AGELESS reproduisent exactement LAST sur les 2 906 cas bien que les tokens JOINT diffèrent de FIXED de 1 208 et 1 240 origines. JOINT perd quatre bonnes réponses nettes dans chaque fenêtre ; UNIT a 11 bonnes réponses nettes supplémentaires dans la première mais borne −0,125 point et trois perdues ensuite. Ni durée dynamique ni pondération volumique ne démontrent un gain. LAG modifie davantage les décisions et dégrade les deux fenêtres. Le signe du volume reste un proxy et non un flux d'ordres. Aucun 60 % confirmé ; LAST apparié local, non CUT. Pas de promotion. 

[Code](run.py) · [Métriques](metrics.json). Rejeu `python run.py <2018-H1-Q1Q2> <2018-H1-Q3> <2018-H1-Q4> <2019-H1-4months>`. Aucune série ni vecteur prédictif publié.
