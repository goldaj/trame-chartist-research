# Incertitude du classement relatif par intervalles — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/109b5a485f2b68c43c72387801a4e1f38bd4d158/results/experiments/20261228_world_d1_interval_rank_certainty/PROTOCOL.md). 80 évaluations, 10 000 combinaisons synthétiques × 4 cibles, 40 000 vérifications des bornes et extrémités, 16 SHA archives Bitstamp natives. 330/695 TRAIN, 365/731 DEV, 2019 et 2020/21. Intervalles de rendement par rapport à la clôture précédente, connus intégralement à l'origine. Pas de simultanéité intraday prétendue.

| Bras | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 56,510 | 58,100 | 53,709 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| RANK | 50,090 | 51,965 | 53,054 | 50,938 | 56,139 | 50,973 | 55,099 | 52,508 |
| LO | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| HI | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| WIDTH | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| MIDRANK | 50,624 | 55,090 | 55,792 | 54,002 | 56,381 | 53,516 | 57,350 | 52,431 |
| JOINT | 51,968 | 53,396 | 56,267 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| LAG-JOINT | 51,968 | 53,396 | 56,267 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| RANK-WIDTH | 50,090 | 51,965 | 53,054 | 50,938 | 56,139 | 50,973 | 55,099 | 52,508 |

BA en %.

**Le résultat principal est structurel : le rang est presque toujours entièrement indéterminé par les bornes.** Audit exact (audit.py, après premiers scores) : parmi 1 426 journées communes TRAIN/DEV, 1 425 ont une intersection commune des quatre intervalles et 1 317 contiennent toutes zéro. Sur 8 556 comparaisons de paires, une seule paire strictement disjointe, aucune paire seulement tangente. La largeur HI−LO vaut donc 3 sur 5 702/5 704 cas cible-jour ; les deux exceptions sont les deux actifs de la même paire disjointe. Dans les deux fenêtres BTC, aucune variation de LO/HI/WIDTH/JOINT, le témoin retardé est identique. Un modèle à alphabet nominal modifié peut néanmoins changer de probabilité ou de décision par lissage même quand le champ est constant : XRP JOINT en 2019 change la BA avec +1 correct net, mais LAG-JOINT égal, donc aucune attribution à un nouvel état. RANK-WIDTH reproduit la BA et les nombres de correctes de RANK sur les huit cohortes.

MIDRANK est différent du rang des clôtures (BTC 245/731 dates en 2020/21), mais BTC 56,381 % contre COUNT 59,011 %, −18 nettes, borne −5,134 point. XRP MIDRANK 57,350 % en 2020/21 contre COUNT 57,029 %, +2 nettes, borne −1,558. Aucun gain transporté. Les intervalles OHLC ne prouvent pas de classement simultané ; ni de loi de marché générale.

TWIN 56,317% gelé descriptif. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`, puis mêmes arguments audit.py. Agrégats uniquement. Aucun 60% confirmé, réserve fermée.
