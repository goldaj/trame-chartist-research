# Monde J+1 : trois donneurs suffisent au plafond, pas à une prévision supérieure

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). Deux replays identiques octet pour octet, 16 SHA, 9 fixtures, 184 contrôles de préfixe. 64 évaluations et 8 plafonds diagnostiques. TRAIN S1 2018, CAL S2, TEST 2019 et 2020–21.

| Cible | TEST | LAST | FIXED | CONTEXT | LAG | REVERSE | Oracle réduit | Borne CONTEXT vs LAST (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 49,608 | 50,042 | 51,968 | 54,877 | 92,621 | -4,838 |
| BTC | 2020–21 | 57,362 | 53,164 | 53,939 | 54,852 | 56,954 | 90,841 | -6,872 |
| ETH | 2019 | 56,510 | 56,510 | 54,269 | 51,055 | 55,276 | 86,852 | -5,445 |
| ETH | 2020–21 | 55,271 | 55,271 | 55,047 | 54,177 | 55,312 | 86,223 | -2,375 |
| XRP | 2019 | 58,100 | 58,100 | 58,235 | 55,626 | 56,418 | 93,763 | -2,359 |
| XRP | 2020–21 | 56,684 | 56,684 | 56,008 | 55,407 | 54,586 | 91,812 | -1,827 |
| LTC | 2019 | 53,709 | 53,709 | 53,709 | 53,709 | 53,709 | 88,731 | 0,000 |
| LTC | 2020–21 | 53,245 | 53,245 | 53,245 | 53,245 | 53,245 | 85,046 | 0,000 |

BTC récent : 509/731 origines routées, 265 bascules (122 réparations,143 dégâts), contre 731 origines dans FIXED et 310 bascules (138/172). Le routage améliore FIXED descriptivement mais reste sous LAST et sous moyenne PEERS 55,199 %. Inverser le compte de désaccord donne 56,954 %, mais demeure sous LAST 57,362 %, borne −3,944 pp : témoin, pas sélection rétrospective. XRP 2019 58,235 % sur 365 jours, deux décisions nettes, borne négative ; récent 56,008 sous 56,684, 15R22D. ETH récent 55,047 vs 55,271. Pour LTC, aucun contexte qualifié, repli exact LAST : pas de nouvelle preuve. Le plafond de trois donneurs reste 85,046–93,763 % selon cible/époque, nettement sous la saturation à 22 experts mais toujours non prédictif. Réduire la multiplicité est nécessaire à l'interprétation, pas suffisant pour trouver le routeur. Aucun signal promu, réserve fermée.
