# J+1 · renouvellement de l'identité des signes des pairs

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/30e4d4dc3864271cbd26fff8e03f57797db9c4e5/results/experiments/20261228_world_d1_peer_sign_identity_turnover/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

88 évaluations, 16 SHA, 64 fixtures exhaustives ; rotation fixe change la distance de Hamming dans 24 couples. Les trois actifs autres que la cible ont un masque binaire courant et précédent. Donner à la majorité actuelle l'identité de ses membres, puis le nombre de signes remplacés, teste une information différente du classement des rendements relatifs. Même support pour tous les bras, 330/695 TRAIN et 365/731 DEV.

**Quotient exact.** H=pop(m)+pop(lag)−2pop(m&lag). Une fois les deux comptes connus, connaître le turnover H ou l'intersection I revient exactement au même. JOINT-TURN et JOINT-OVERLAP ont des probabilités identiques bit à bit dans les huit fenêtres, non seulement des scores identiques ; même nominal et reparamétrage des cellules occupées. Ce sont deux codages d'une même information.

| Cible | DEV | LAST | COUNT | LAG-COUNT | JOINT-TURN | PAIR-ID | PAIR-CALENDAR |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,041 | 50,975 | 51,092 | 50,859 |
| ETH | 2019 | 56,510 | 53,396 | 51,123 | 51,730 | 54,452 | 53,962 |
| XRP | 2019 | 58,100 | 56,689 | 56,290 | 55,483 | 56,561 | 54,291 |
| LTC | 2019 | 53,709 | 54,332 | 55,015 | 55,308 | 55,953 | 57,042 |
| BTC | 2020–21 | 57,362 | 59,011 | 52,539 | 52,539 | 51,549 | 50,563 |
| ETH | 2020–21 | 55,271 | 55,506 | 57,495 | 56,998 | 54,691 | 56,929 |
| XRP | 2020–21 | 56,684 | 57,029 | 53,539 | 54,134 | 53,148 | 53,888 |
| LTC | 2020–21 | 53,245 | 51,533 | 51,891 | 51,731 | 53,351 | 54,405 |

Pour BTC sur 2020–21, H diffère de la rotation sur seulement 37/731 jours, et le masque précédent diffère de sa rotation calendrier sur 123. JOINT-TURN 52,539 % contre COUNT 59,011 %, 98 réparations et 146 dégradations (−48 réponses), borne −9,781. Il **ne change aucune décision** face à LAG-COUNT sur cette fenêtre, malgré un espace de contextes plus riche. CURRENT-ID 57,193 % contre COUNT, de sorte que l'identité simple ne suffit pas davantage. Le témoin plus ancien 58,189 % est supérieur aux vrais turn­overs mais toujours inférieur à COUNT.

ETH LAG-COUNT 57,495 % en 2020–21, borne −0,037 face à COUNT ; pas de gain confirmé. LTC le contrôle à permutation calendrier 54,405 % gagne 23 réponses vs COUNT et borne +0,761, mais vs LAST borne −1,429 et vs PAIR-ID borne −1,033 ; aucun gain spécifique attribuable au bon appariement. Il ne faut ni promouvoir un témoin choisi après score ni régler de nouveaux décalages sur cette cohorte.

Référence locale COUNT, vecteurs CUT/TWIN non appariés ; réserve intacte, aucun prix, poids, prévision individuelle ni recommandation de placement publié. Pas de transfert robuste.
