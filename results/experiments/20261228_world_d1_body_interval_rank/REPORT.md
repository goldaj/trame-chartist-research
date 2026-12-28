# Rang relatif des corps et ouvertures — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/865447ac26e6fa44ec0794c0ea8f8fbadf6106bc/results/experiments/20261228_world_d1_body_interval_rank/PROTOCOL.md). 80 évaluations, 10 000 combinaisons d'intervalles ×4 cibles, 6 561 couples d'extrémités ×4 cibles. 16 SHA archives Bitstamp natives, 330/695 TRAIN, 365/731 DEV, exact Fraction, aucune utilisation future. Le corps est une enveloppe d'extrémités O/C observable à la clôture, pas une prétention sur toutes les cotations intraday ; GAP concerne le mouvement vers l'ouverture seulement.

| Bras | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 56,510 | 58,100 | 53,709 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| RANK | 50,090 | 51,965 | 53,054 | 50,938 | 56,139 | 50,973 | 55,099 | 52,508 |
| OPEN-RANK | 52,950 | 56,569 | 58,748 | 52,020 | 51,892 | 56,543 | 53,411 | 50,932 |
| BODY-LO | 54,397 | 55,228 | 56,840 | 53,529 | 56,896 | 56,583 | 58,096 | 51,077 |
| BODY-WIDTH | 53,782 | 53,816 | 56,063 | 54,670 | 57,172 | 56,307 | 56,801 | 51,373 |
| BODY-JOINT | 53,782 | 53,836 | 55,513 | 54,677 | 56,920 | 56,238 | 57,319 | 51,358 |
| BODY-LAG | 48,630 | 56,599 | 54,193 | 53,168 | 57,797 | 55,824 | 54,111 | 52,218 |
| GAP-JOINT | 45,240 | 54,521 | 60,837 | 51,156 | 55,395 | 54,858 | 55,481 | 48,999 |
| FULL-JOINT | 51,968 | 53,396 | 56,267 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |

BA en %.

- BTC 2020/21 : corps de largeur maximale sur 572/731 dates contre 731/731 pour FULL ; 159 codes distincts, 264 différents du retard. L'information se désature, mais BODY-JOINT 56,920 % contre COUNT 59,011 %, −10 correctes nettes, borne −4,117 point ; retard 57,797 % concurrent. BODY-LO 2019 +10 nettes, borne −0,672 ; échec de transport.
- ETH BODY-LO 55,228 % contre COUNT 53,396 % en 2019, borne +0,181, mais BODY-LAG 56,599 % supérieur ; 2020/21 même nombre brut de correctes que COUNT. XRP GAP-JOINT 60,837 % vs COUNT 56,689 % en 2019, +15 correctes nettes, borne +1,000 vsCOUNT et +0,297 vsFULL ; mais 55,481 % en 2020/21 vs 57,029 %, −11 nettes. Point local à plus de 60 % non confirmé ; aucune sélection après les résultats.
- **Quotient de GAP** : tous les intervalles GAP contiennent zéro ; LO=0 toujours (la borne haute d'un pair est ≥0, la basse de la cible ≤0). Si le gap de la cible est positif, HI=3 ; sinon sa borne haute est zéro, donc HI=#pairs à gap strictement négatif. Vérifié exactement sur 5 704 cas cible-jour TRAIN/DEV, 431 gaps nuls traités selon convention stricte. GAP-JOINT est donc un code conditionnel de signes d'ouverture, pas une mesure de dispersion de rendements. Un gain local ne justifie pas une nouvelle grammaire de rang.

TWIN 56,317% gelé descriptif. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`, puis mêmes arguments audit.py. Agrégats uniquement. Aucun 60% confirmé, réserve fermée.
