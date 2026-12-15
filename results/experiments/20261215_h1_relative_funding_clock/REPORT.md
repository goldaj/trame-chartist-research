# H+1 · Le différentiel de funding ne prédit pas mieux le BTC

| Bras | S1 2021 (4 344 h) | S2 2021 (4 415 h) |
|---|---:|---:|
| CUT local | 52,643 % | 54,962 % |
| Retours BTC seuls | 53,032 % | 54,712 % |
| Funding BTC réglé | 52,613 % | 54,619 % |
| Funding relatif ETH–BTC | 52,801 % | 54,758 % |
| Funding relatif retardé | 53,010 % | 54,712 % |

Le différentiel est meilleur que le funding BTC seul, mais ne bat ni CUT ni les retours seuls sur les deux lots. Delta vs CUT : +0,158 point (IC95 % −0,259 à +0,588) puis −0,205 (−0,572 à +0,158). Seuls **540 et 549 règlements distincts** sous-tendent les 4 279/4 365 heures qualifiées. Les taux BTC/ETH sont associés par leur date de règlement exacte et pas par interpolation de taux annoncés.

[Protocole](PROTOCOL.md) fixé à `24240d01f641f4078f67f479920eae96274d0ea9`, [mesures et empreintes](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H CUT_NPZ DOSSIER_ETH_FUNDING DOSSIER_BTC_FUNDING`. 8 586 origines TRAIN, repli CUT ailleurs. Fixture de règlement manquant (intervalle intérieur cassé) et délai passé. Aucune réserve ni compte utilisé.