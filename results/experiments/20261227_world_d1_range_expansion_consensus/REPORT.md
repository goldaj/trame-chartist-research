# Consensus d'expansion des fourchettes quotidiennes

Préenregistrement [`0f773c652d7ed4353271c9866f732b8321442fa8`](https://github.com/goldaj/trame-chartist-research/commit/0f773c652d7ed4353271c9866f732b8321442fa8) (origine minimale clarifiée avant calcul). 56 ajustements, 4 actifs, 2 fenêtres, seize archives Bitstamp natives SHA-256 vérifiées, fixture chronologique et invariance PASS. Deux sorties identiques, puis deux relectures identiques avec l'agrégat O/Q préenregistré ajouté sans changer les résultats antérieurs. Réserve fermée.

| Test | Actif | TRAIN | N | P/Q différents | O/Q différents | LAST | OWN-RANGE | PEER-SIGN | PEER-RANGE | LAG | PEER-BOTH | OWN-PEER-RANGE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019 | BTC | 342 | 365 | 179 | 74 | 51.005 | 53.759 | 51.005 | 51.533 | 51.005 | 52.215 | 53.777 |
| 2019 | ETH | 342 | 365 | 185 | 65 | 56.510 | 56.288 | 54.276 | 56.572 | 56.510 | 57.580 | 57.884 |
| 2019 | XRP | 342 | 365 | 184 | 96 | 58.100 | 58.100 | 58.937 | 58.303 | 58.100 | 59.804 | 58.303 |
| 2019 | LTC | 342 | 365 | 178 | 90 | 53.709 | 53.604 | 53.311 | 56.074 | 53.709 | 52.808 | 53.889 |
| 2020–21 | BTC | 707 | 731 | 395 | 175 | 57.362 | 52.901 | 57.362 | 55.138 | 55.181 | 50.060 | 52.668 |
| 2020–21 | ETH | 707 | 731 | 404 | 163 | 55.271 | 55.530 | 57.538 | 52.698 | 55.271 | 54.384 | 52.768 |
| 2020–21 | XRP | 707 | 731 | 393 | 173 | 56.684 | 56.684 | 57.538 | 54.554 | 56.684 | 56.026 | 55.283 |
| 2020–21 | LTC | 707 | 731 | 388 | 163 | 53.245 | 49.484 | 54.245 | 53.845 | 50.622 | 54.338 | 50.711 |

BA en %. Borne 5% appariée (pp) pour PEER-RANGE :

| Test | Actif | vs LAST | vs PEER-SIGN | vs LAG |
|---|---|---:|---:|---:|
| 2019 | BTC | -4.139 | -4.139 | -4.139 |
| 2019 | ETH | -3.497 | -1.613 | -3.497 |
| 2019 | XRP | -3.729 | -5.316 | -3.729 |
| 2019 | LTC | -1.751 | -1.284 | -1.751 |
| 2020 | BTC | -4.381 | -4.381 | -2.269 |
| 2020 | ETH | -5.066 | -7.549 | -5.066 |
| 2020 | XRP | -5.027 | -6.104 | -5.027 |
| 2020 | LTC | -1.825 | -3.372 | 0.438 |

Aucun bras incluant l'expansion ne gagne contre LAST avec borne positive dans les huit couples. BTC 2020/21 : PEER-RANGE 55,138 % vs LAST 57,362 %, borne −4,381 pp ; retard 55,181 %, combinaison signe/range 50,060 %. Les états sont réellement différents (395/731 P/Q, 175/731 propre/majorité des pairs), mais cette distinction n'apporte pas de signal directionnel démontré. ETH conserve le gain déjà observé du témoin signe des pairs, non de l'expansion. LTC récent PEER-BOTH 54,338 % vs LAST 53,245 %, borne négative et sous contrôle signe avec borne également négative. Ne pas réajuster l'horizon médian à la lecture du TEST.

Reproduction : `python runner.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`. Origines t≥22 pour le retard, zéro exclusion additionnelle par volume sur cette grille ; bootstrap blocs 30 jours. Attribution Bitstamp et termes amont, aucune observation privée, modèle ajusté ou prévision individuelle publiée. TWIN seulement descriptif. Aucune promotion.
