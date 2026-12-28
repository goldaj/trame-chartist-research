# Clôture relative contre les fourchettes des pairs — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/a35c0140d3112f777a1c6dac5d572ba4e50b9e39/results/experiments/20261228_world_d1_cross_range_settlement/PROTOCOL.md). 80 évaluations, 10 000 configurations synthétiques ×4 cibles, 16 SHA Bitstamp natifs. 330/695 TRAIN, 365/731 DEV, 2019 et 2020/21. Rendements normalisés à la clôture précédente, plages déjà closes, pas de simultanéité postulée.

| Bras | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 56,510 | 58,100 | 53,709 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| RANK | 50,090 | 51,965 | 53,054 | 50,938 | 56,139 | 50,973 | 55,099 | 52,508 |
| OUT | 51,439 | 48,623 | 55,784 | 54,167 | 58,612 | 55,064 | 56,289 | 49,748 |
| INSIDE | 51,439 | 48,623 | 55,784 | 54,167 | 58,737 | 55,064 | 56,289 | 49,748 |
| INV | 53,116 | 53,856 | 55,053 | 56,156 | 52,824 | 53,019 | 56,280 | 50,760 |
| INVINSIDE | 54,314 | 55,521 | 55,709 | 56,134 | 52,995 | 53,599 | 54,614 | 50,556 |
| BOTH | 54,147 | 52,600 | 54,329 | 53,033 | 54,812 | 53,779 | 55,213 | 49,025 |
| OUT-LAG | 52,252 | 52,289 | 59,555 | 49,122 | 56,749 | 52,465 | 54,084 | 52,718 |
| BODY-OUT | 48,612 | 52,836 | 50,347 | 51,216 | 55,104 | 51,871 | 54,633 | 52,187 |

BA en %.

- BTC DEV2020/21 OUT 58,612 % contre COUNT 59,011 %, +6 correctes nettes mais BA inférieure et borne −2,443 point. INSIDE 58,737 %, +7 correctes nettes, borne −2,312. OUT et INSIDE diffèrent sur une seule décision ; exact même décision sur les sept autres cohortes, malgré probabilités différentes. INV et INVINSIDE −43 nettes chacun ; BODY-OUT −27 nettes. La sortie de fourchette est observable, mais pas de gain attribué.

- **Redondance structurelle** : si les plages des pairs ont une intersection commune, aucun close ne peut être à la fois au-dessus d'un pair et au-dessous d'un autre, donc |OUT|=3−INSIDE. Si elles contiennent zéro, le signe de OUT est en plus déterminé par le signe du close cible lorsqu'il est non nul. Audit exact sur 5 704 cas cible-jour TRAIN/DEV : zéro écart à |OUT|=3−INSIDE, 127 groupes (actif,COUNT,INSIDE), un seul groupe ambigu sur OUT signé. Cette identité explique la quasi absence de nouvel état : elle n'implique pas que les tables aient les mêmes probabilités (alphabets et prior différents). Le contraste OUT−INSIDE ne constitue pas une source indépendante.

- XRP témoin OUT-LAG 59,555 % en 2019 vs COUNT 56,689, +10 nettes mais borne −1,109 ; 2020/21 54,084 % sous COUNT. LTC INV 56,156 % en 2019 vsCOUNT54,332 puis50,760 vs51,533. Aucun transport. Le signe commun de a_i et b_i lorsque tous deux non nuls découle de l'inclusion des clôtures dans leur intervalle ; OUT et INV ne sont pas généralement identiques (BTC 549/731 écarts).

TWIN descriptif. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`, puis mêmes arguments audit.py. Agrégats uniquement. Aucun 60% confirmé, réserve fermée.
