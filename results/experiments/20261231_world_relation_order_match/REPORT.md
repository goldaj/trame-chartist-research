# Multi-actifs · Concordance des mots de deux relations

Protocole avant calcul `c33dc25bc2bf3abf925ceb568709fe65777f1c6e`. 16/16 BA témoins parent,16 SHA,225 couples géométriques,15 625 fixtures (1 440 distinctions joint/bag,2 646 joint/reverse),188 préfixes; 2 relectures CPU .918/.906 secondes identiques SHA256 `b291ad943ef85a6377c6423d48ff95e77af56416c03f30ef4d26719858845acd`.

| Actif / DEV | LAST | COUNT | PEER-JOINT | LAG-JOINT | PEER-BAG | LAG-BAG | PEER-REVERSE | LAG-REVERSE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.651 | 48.397 | 51.005 | 48.712 | 51.101 | 51.005 | 49.887 |
| BTC 2020 | 57.362 | 57.365 | 55.487 | 57.362 | 54.481 | 49.527 | 57.362 | 48.970 |
| ETH 2019 | 56.510 | 52.652 | 54.747 | 56.510 | 54.198 | 53.795 | 56.510 | 54.305 |
| ETH 2020 | 55.271 | 57.356 | 53.322 | 55.271 | 53.322 | 53.435 | 55.271 | 52.992 |
| XRP 2019 | 58.100 | 56.267 | 53.379 | 58.100 | 53.529 | 58.100 | 58.100 | 58.100 |
| XRP 2020 | 56.684 | 55.998 | 51.512 | 56.684 | 51.419 | 56.684 | 56.684 | 56.684 |
| LTC 2019 | 53.709 | 54.557 | 51.321 | 53.709 | 52.395 | 53.709 | 53.709 | 53.709 |
| LTC 2020 | 53.245 | 51.372 | 54.436 | 53.245 | 54.223 | 53.245 | 53.245 | 53.245 |

**Les coïncidences exactes n'aident pas la direction.** Le BTC récent PEER-JOINT55,487 vs LAST57,362 COUNT57,365; borne −4,757/−4,623pp. PEER-BAG54,481 bat le témoin retard49,527 (borne +1,421pp) mais reste sous LAST (−5,771). PEER-REVERSE57,362 est exactement LAST et bat le retard48,970; ce n'est pas une nouvelle correction. ETH récent PEER-REVERSE même phénomène. XRP PEER-JOINT/BAG 51,512/51,419 vs LAST56,684, les retards sont des alias LAST. LTC récent PEER-JOINT54,436 vs LAST53,245 et COUNT51,372, bornes −2,352/−1,313pp, pas significatif. Un seul plafond supporté ≥60% (XRP 2019, LAG-BAG60,173), décision réelle58,100 alias LAST. 

Sur 48 autres évaluations/rejeux, 0 bornes positives LAST, 2 COUNT, 0 conjointes ; 3/24 positives vs retard réel, 24 alias LAST, 0 BA≥60. Le mot trié efface l'ordre tandis que l'inversé ne doit pas être interprété comme un nouvel alphabet ; palindromes exact=reverse, sinon les comptages exact+reverse=bag. Les gains contre retard faible ne valident pas une synchronie directionnelle. Aucun nouveau candidat promu, réserve fermée. Rejeu `python check.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`.
