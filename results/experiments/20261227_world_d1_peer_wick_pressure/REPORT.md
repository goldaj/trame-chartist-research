# Pression des mèches entre actifs

Protocole avant fit a35b0da023ab94131a9f967adad6a7d8bdf4baa4. Pression sign(mèche basse − haute), calcul rationnel exact ; invariance affine et miroir sur fixtures petites OHLC. 16 SHA, deux replays identiques, 64 ajustements, dates appariées pour quatre actifs.

| Cible | Fenêtre | N | LAST | COUNT | OWN-WICK | PEER-WICK | COUNT-WICK | LAG-WICK | OPPOSITION | OWN-PEER |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 365 | 51,005 % | 51,968 % | 51,005 % | 49,360 % | 50,407 % | 56,473 % | 51,738 % | 48,463 % |
| ETH | 2019–2019 | 365 | 56,510 % | 53,396 % | 56,510 % | 53,414 % | 58,744 % | 53,287 % | 55,825 % | 48,073 % |
| XRP | 2019–2019 | 365 | 58,100 % | 56,267 % | 52,413 % | 55,324 % | 57,097 % | 53,582 % | 57,602 % | 53,778 % |
| LTC | 2019–2019 | 365 | 53,709 % | 53,086 % | 53,709 % | 51,824 % | 51,764 % | 52,342 % | 55,068 % | 51,547 % |
| BTC | 2020–2021 | 731 | 57,362 % | 59,011 % | 57,362 % | 54,957 % | 57,319 % | 51,595 % | 54,552 % | 52,033 % |
| ETH | 2020–2021 | 731 | 55,271 % | 55,506 % | 55,271 % | 55,383 % | 55,672 % | 54,374 % | 55,271 % | 54,043 % |
| XRP | 2020–2021 | 731 | 56,684 % | 57,029 % | 56,669 % | 54,873 % | 55,841 % | 52,076 % | 56,202 % | 56,122 % |
| LTC | 2020–2021 | 731 | 53,245 % | 51,533 % | 53,245 % | 51,031 % | 50,112 % | 50,792 % | 52,462 % | 53,101 % |

BTC 2020–21 : pression des pairs différente du jour précédent sur 521/731 dates. PEER-WICK 54,957 % vs COUNT 59,011 %, borne −5,877 pp ; COUNT-WICK 57,319 %, inférieur à COUNT. OWN-WICK reproduit LAST exactement en direction (agrégats de réparations et dégradations nuls). Le témoin LAG-WICK 56,473 % en 2019 a bornes descriptives +0,835 pp vs LAST et +0,235 vs COUNT ; 51,595 % dans la fenêtre suivante. Ne pas sélectionner ce témoin après observation. ETH COUNT-WICK 58,744 % en 2019, sans borne positive vs LAST, 55,672 % ensuite. Aucun transport. Pas de comparaison appariée TWIN, pas de signal validé ni réserve utilisée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
