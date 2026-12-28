# Horloges multi-actifs de retrait du mouvement dominant

**Verdict : pas de gain directionnel transportable.** 64 évaluations, 62500 fixtures, 375000 préfixes, 16 SHA natifs vérifiés. [Protocole](PROTOCOL.md) gelé dans `49bff4014034ccb145930e29920828ad60dba7f7`, [code](run.py), [agrégats](metrics.json). Trois pairs par cible, parseurs indépendants : pas de synchronisation forcée des frontières. Fraîcheur = âge du token, non délai réseau. 

| Cible | DEV | LAST | COUNT | MAX | LAST-REMOVE | FIX4 | UNIT | FRESH | LAG-FRESH |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 50.159 | 49.291 | 50.706 | 49.875 | 50.974 | 54.912 |
| ETH | 2019 | 56.510 | 53.396 | 52.758 | 55.258 | 51.466 | 52.444 | 48.064 | 54.875 |
| XRP | 2019 | 58.100 | 56.689 | 56.478 | 51.086 | 55.370 | 58.462 | 50.347 | 51.018 |
| LTC | 2019 | 53.709 | 53.724 | 56.434 | 55.871 | 53.889 | 54.047 | 50.938 | 56.374 |
| BTC | 2020–21 | 57.362 | 59.011 | 56.200 | 51.791 | 56.927 | 53.232 | 53.691 | 53.771 |
| ETH | 2020–21 | 55.271 | 55.506 | 54.539 | 50.421 | 54.027 | 56.280 | 53.601 | 53.585 |
| XRP | 2020–21 | 56.684 | 57.029 | 55.151 | 55.947 | 55.130 | 54.859 | 54.563 | 56.533 |
| LTC | 2020–21 | 53.245 | 51.533 | 53.726 | 50.544 | 52.214 | 51.873 | 52.918 | 51.296 |

BA en %, TRAIN 346 puis711. Pour BTC récent : clôtures pairs MAX598 / LAST-REMOVE419 / FIX4 546 / UNIT273, 502/250/0/0 déclenchements. 321/260/112/38 jours avec 0/1/2/3 co-clôtures MAX. 117 jours aucun pair frais, FRESH distinct du vote plein 473/731. MAX56,200 vs COUNT59,011, −13 correctes nettes et borne −5,072 pp. FRESH53,691,−32 nettes. FIX4 56,927 supérieur MAX en BA sans gain vs COUNT. UNIT ne déclenche jamais, comme prévu par l'identité somme entière; contrôle plafond8, pas durée appariée.

LTC MAX56,434 en2019 vs53,724 (borne négative), 53,726 récent vs COUNT51,533 (+18 correctes nettes, borne+0,106 pp). Mais LAST53,245, gain 0.481 pp, brut 0.410 pp, borne -1.944 pp; aucun gain robuste face au témoin fort. Pas de preuve de transport sur les quatre actifs liés, cohortes réutilisées, bootstrap descriptif. TWIN non apparié, réserve fermée, aucune promotion.
