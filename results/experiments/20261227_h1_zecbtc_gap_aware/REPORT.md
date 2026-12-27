# ZEC/BTC relatif H+1 — transfert à support commun

**Nouveau jeu horaire qualifié malgré 12 lacunes ; gain descriptif BTC non établi.** 4 ZIP et CHECKSUM Binance spot ZECBTC et 4 JSON natifs BTC/USD Bitstamp, SHA-256 épinglés. 2916/2928 heures sur les quatre mois 2019. Le [source gate initial](../20261227_h1_zecbtc_relative_transport/SOURCE_GATE.md) s'est arrêté avant ajustement à cause des 12 heures absentes. Le protocole gap-aware distinct a été gelé avant tout ajustement ; intersection stricte + 40 observations contiguës et cible suivante, aucun remplissage. TRAIN 1374, DEV 1337 heures, trois segments DEV 249/245/843. Aucune réserve ni donnée après 2021.

| Cible | Bras | BA | Delta LAST (pp) | Borne inf. (pp) | Changements | Réparations / dégradations |
|---|---|---:|---:|---:|---:|---:|
| BTCUSD | LAST | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | OWN | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | OTHER | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | DETAIL | 57.069 % | 0.589 | -0.973 | 168 | 88 / 80 |
| BTCUSD | LAG | 54.024 % | -2.456 | -4.221 | 147 | 57 / 90 |
| BTCUSD | OTHER-ONLY | 51.693 % | -4.787 | -7.607 | 667 | 302 / 365 |
| ZECBTC | LAST | 53.487 % | 0.000 | 0.000 | 0 | 0 / 0 |
| ZECBTC | OWN | 51.518 % | -1.969 | -5.586 | 690 | 334 / 356 |
| ZECBTC | OTHER | 50.990 % | -2.497 | -4.436 | 362 | 180 / 182 |
| ZECBTC | DETAIL | 51.039 % | -2.448 | -5.535 | 483 | 221 / 262 |
| ZECBTC | LAG | 50.431 % | -3.055 | -5.721 | 579 | 274 / 305 |
| ZECBTC | OTHER-ONLY | 50.080 % | -3.407 | -6.641 | 675 | 317 / 358 |

**Conclusion.** BTC DETAIL 57,069 % contre LAST/OWN/OTHER 56,480 % (+0,589 pp, borne descriptive −0,973) ; 168 changements, 88 réparations, 80 dégradations. LAG 54,024 %. Pas de gain confirmé et pas de transport du négatif J1 vers preuve horaire. ZEC/BTC LAST 53,487 %, tous autres bras inférieurs. La source est une cotation relative sur Binance, non le contrat Hyperliquid, et ne démontre pas la disponibilité historique effective.

### Diagnostic de capacité de réparation (non causal)

DETAIL BTC change 12,592 % de masse équilibrée de décisions, donc un plafond de modification supérieur à l'écart de 3,520 pp qui sépare LAST de 60 % sur ce lot. Parmi ces changements, la masse équilibrée réellement réparée est 6,591 pp. Un oracle rétrospectif qui accepte seulement les décisions réparatrices atteindrait 63,071 % sur cette cohorte, mais il connait la réponse et n'est pas un prédicteur. Le modèle causal testé n'extrait que +0,589 pp. Ce diagnostic distingue la capacité de diversité (suffisante sur ce lot) et sa détectabilité (non démontrée) ; ne pas ajuster de sélecteur sur DEV. OWN et OTHER ont masse zéro, ne peuvent améliorer BA quel que soit le choix entre leurs décisions et LAST. Le tableau JSON fournit les mêmes mesures sur tous les bras, sans prédictions individuelles.

Protocole avant fit : `dad16102e7bccd64bd587680d4c0c2f7790f56e1`. Deux sorties identiques Python/NumPy, contrôles causalité, timestamps, prix OHLC et SHA PASS. 12 ajustements, deux cibles corrélées. Reproduction : `python runner.py BTC_H1_2019 ZECBTC_H1_ARCHIVES` ; fichiers et checksums dans metrics.json. CUT 55,308 % historique non apparié. Aucun 60 % confirmé, aucune promotion, aucun conseil financier.
