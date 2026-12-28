# Quantification des poids de fiabilité retardés

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/8cd6698a00fbcb64e444fdc75c194a65cfe0c7bb/research/glass_ceiling/20261228_world_peer_reliability_sign_quantization/PROTOCOL.md). 80 évaluations/replays, 8 704 contrôles synthétiques et 40/40 anciens couples BA/taux brut reproduits (dont ALL-NEG équivalent par renommage à LAG-MAJ, ce n'est pas une nouvelle information). TRAIN court 272/637 et complet 330/695 sur mêmes origines 2019/2020–21. Aucune nouvelle source ni réserve.

| Cible (2020–21) | COUNT complet | LAG30 | SIGN-WEIGHT | ALL-NEG | POS-ONLY | NEG-ONLY | ROT-SIGN | N-POS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 59.011 % | 59.954 % | 58.971 % | 55.104 % | 51.237 % | 55.230 % | 54.790 % | 53.882 % |
| ETH | 55.506 % | 55.948 % | 58.725 % | 57.178 % | 53.377 % | 57.399 % | 57.053 % | 54.442 % |
| XRP | 57.029 % | 54.812 % | 54.947 % | 55.191 % | 55.244 % | 54.809 % | 55.916 % | 56.622 % |
| LTC | 51.533 % | 52.243 % | 52.240 % | 52.774 % | 50.522 % | 51.274 % | 51.553 % | 52.725 % |

BTC : le signe seul des trois poids diffère du vote pondéré sur 48/731 origines. 537 jours sans poids positif, 98 avec un, 64 deux, 32 trois ; 82 jours avec au moins un poids nul. La quantification SIGN-WEIGHT 58,971 % vs LAG30 59,954 %, 25 décisions changées, +9 correctes nettes pour la pondération exacte (17 réparations/8 dommages), borne descriptive −0,156 point face au signe. Le signe absolu et l'orientation moyenne ne suffisent donc pas à reproduire le point brut ; mais la contribution d'amplitude n'est pas qualifiée. ALL-NEG 55,104 % ; le contraste LAG30/ALL-NEG a une borne descriptive +1,726 point, mais LAG30 reste non qualifié face au meilleur socle COUNT complet (59,011 %, borne −0,314). POS-ONLY 51,237 %, NEG-ONLY 55,230 %, ROT-SIGN54,790 %, N-POS53,882 %.

**ETH SIGN-WEIGHT 58,725 % contre COUNT 55,506 %, +21 correctes nettes (42R/21H), borne +1,630 point et vs LAST +26 nettes borne +1,709.** Face à ALL-NEG gain +12 correctes, borne +0,034 point seulement ; face à LAG30 +21 nettes, borne +1,477. En 2019 SIGN-WEIGHT 56,393 % ne bat pas LAST 56,510 %. Cette association est intéressante mais locale, calibration NLL plutôt dégradée, pas de qualification simultanée ni d'objectif 60 %. XRP 59,668 % en 2019, chute 54,947 % en 2020/21. Ne pas retuner cette famille. [Agrégats](metrics.json), aucune promotion.
