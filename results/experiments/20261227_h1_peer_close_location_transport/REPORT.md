# Position de clôture d'un pair — H+1 BTC/LTC

Préenregistrement [`1d7ce48f1cb3ef5480932f178e28a23a61bb47ef`](https://github.com/goldaj/trame-chartist-research/commit/1d7ce48f1cb3ef5480932f178e28a23a61bb47ef). 14 ajustements, 1452 TRAIN / 1448 DEV, huit archives Bitstamp natives SHA-256 vérifiées, 22 origines écartées pour volume sur le support t−2..t ; octobre absent n'est pas comblé. Fixture PASS, deux exécutions identiques. Bootstrap journées UTC entières stratifié par mois (30 et 31 journées); réserve fermée.

| Actif | P/Q discordances | LOCAL signe/position discordances | LAST | OWN-LOC | PEER-SIGN | PEER-LOC | LAG | PEER-BOTH | OWN-PEER-LOC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 333 | 270 | 57.261 | 57.261 | 57.261 | 57.261 | 57.261 | 56.492 | 56.356 |
| LTC | 270 | 333 | 53.545 | 55.719 | 52.645 | 51.637 | 53.545 | 52.758 | 54.546 |

BA en %.

| Actif | Bras | Borne vs LAST | Borne vs signe pair | Borne vs retard | Bascules vs LAST |
|---|---|---:|---:|---:|---:|
| BTC | OWN-LOC | 0.000 | 0.000 | 0.000 | 0 |
| BTC | PEER-LOC | 0.000 | 0.000 | 0.000 | 0 |
| BTC | OWN-PEER-LOC | -1.863 | -1.863 | -1.863 | 80 |
| LTC | OWN-LOC | 0.846 | 1.389 | 0.846 | 177 |
| LTC | PEER-LOC | -3.714 | -2.304 | -3.714 | 247 |
| LTC | OWN-PEER-LOC | -0.306 | 0.259 | -0.306 | 174 |

BTC : cinq bras exactement LAST 57,261 % malgré 333 discordances pair; les interactions changent réellement des décisions mais sous-performent. La piste de consensus quotidien n'est pas reproduite avec un seul pair. LTC : le **seul** gain avec borne positive est OWN-LOC 55,719 % vs LAST 53,545 %, +2,174 pp, borne +0,846, 177 bascules ; il vient de sa propre position de clôture, pas de BTC. Aucun transport BTC ni validation indépendante ; ne pas sélectionner en réajustant cette période. La position du pair LTC n'est pas équivalente à une majorité de trois, et les dates H1 ne reproduisent pas les dates J1.

Reproduction : `python runner.py BTC_H1_2019 LTC_H1_2019` avec archives épinglées. Attribution Bitstamp, aucune valeur par cas ni données de réserve. CUT non apparié. Aucun candidat promu.
