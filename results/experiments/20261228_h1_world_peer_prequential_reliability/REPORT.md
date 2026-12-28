# Transfert H+1 de la fiabilité préquentielle des pairs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/0fadcb27eb5411befa9f56c0e71b76b6b2a74be5/results/experiments/20261228_h1_world_peer_prequential_reliability/PROTOCOL.md). 36 évaluations, 1 536 contrôles synthétiques, douze SHA natifs, 1 371 TRAIN et 1 371 DEV appariés par actif, COUNT complet TRAIN 1 458. Les deux périodes disjointes 2019 sont internes au corpus exploratoire ; amorce empêche de traverser le trou. Deux pairs au lieu de trois, poids calculés sur 30/90 heures, ce n'est pas la même durée civile que J1. Aucune réserve ni acquisition.

| Cible | LAST | COUNT complet | W30 | W90 | LAG30 | SIGN-LAG | ROT-LAG | LAG-COUNT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56.835 % | 55.517 % | 55.556 % | 55.903 % | 55.949 % | 52.178 % | 53.503 % | 54.960 % |
| LTC | 53.297 % | 53.297 % | 54.490 % | 52.756 % | 52.917 % | 51.390 % | 52.541 % | 52.993 % |
| ETH | 55.021 % | 54.512 % | 54.648 % | 54.642 % | 54.919 % | 54.987 % | 54.965 % | 54.853 % |

BTC LAG30 55,949 % vs COUNT55,517 %, +4 correctes nettes, borne −0,896 point. LAST 56,835 %, LAG30 perd 13 nettes vs LAST, borne −2,112 points. ETH SIGN-LAG 54,987 % vs LAST55,021 %, −1 correcte nette, borne −1,087 point. LTC W30 54,490 % vs LAST53,297 %, +15 correctes, borne −0,001 point. Aucun transfert robuste des gains J1 et aucun 60 % confirmé.

**Le témoin contemporain ROT30 n'est pas informatif à deux pairs.** Les trois cibles donnent exactement 0 changement de décision par rapport à W30. Pour signes de pairs a,b égaux, échanger w1,w2 laisse w1·a+w2·b inchangé ; s'ils sont opposés, il change seulement le signe du vote. Le contexte COUNT indique précisément s'ils sont égaux ou discordants, donc la permutation de vote est une bijection de l'alphabet conditionné par COUNT, et la table à masse uniforme est invariante. Ce n'est pas une preuve d'inutilité des identités. Ce raisonnement ne s'applique pas à ROT-LAG, car COUNT est contemporain et ne détermine pas les signes de la bougie précédente. Le témoin doit être adapté à deux pairs plutôt que réutilisé comme s'il y en avait trois. [Agrégats](metrics.json), aucune promotion.
