# Compte des pairs : mutualisation ordinale sans nouveau seuil

48 ajustements/rejeux (16 témoins LAST/COUNT à parité exacte, 32 bras de mutualisation), quatre actifs, 2019 / 2020–21, sources 16 SHA, fixtures PAVA PASS, réserve fermée. Même support et mêmes dates déjà explorées. Aucun poids ajusté publié.

| Cible | TEST | LAST | COUNT | MONO-UP | MONO-DOWN | MONO-TRAIN | PERM-TRAIN |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 51.968 % | 51.005 % | 51.968 % | 51.968 % | 51.968 % |
| ETH | 2019 | 56.510 % | 53.396 % | 56.510 % | 53.337 % | 53.337 % | 52.593 % |
| XRP | 2019 | 58.100 % | 56.267 % | 58.100 % | 56.267 % | 56.267 % | 56.267 % |
| LTC | 2019 | 53.709 % | 53.086 % | 53.709 % | 53.086 % | 53.086 % | 53.724 % |
| BTC | 2020–2021 | 57.362 % | 59.011 % | 57.362 % | 59.011 % | 59.011 % | 59.011 % |
| ETH | 2020–2021 | 55.271 % | 55.506 % | 55.271 % | 57.538 % | 57.538 % | 55.204 % |
| XRP | 2020–2021 | 56.684 % | 57.029 % | 56.684 % | 57.538 % | 57.538 % | 55.489 % |
| LTC | 2020–2021 | 53.245 % | 51.533 % | 53.245 % | 54.257 % | 54.257 % | 51.986 % |

**BTC 2020/21 :** MONO-DOWN, MONO-TRAIN et PERM-TRAIN exactement COUNT 59,011 % et ses 22 corrections ; MONO-UP exactement LAST 57,362 %. Les deux modèles de pooling choisis sur TRAIN réduisent la NLL directionnelle équilibrée par rapport à COUNT : ordre réel +0,007362 nat (borne +0,000546), ordre permuté +0,007272 nat (borne +0,000236). Le bénéfice probabiliste ne démontre ni avantage d'ordre ni nouveau choix directionnel. 2019 MONO-TRAIN/perm et COUNT même BA et mêmes décisions ; NLL de MONO-TRAIN se dégrade. Ne pas modifier le seuil a posteriori.

ETH récent MONO-TRAIN 57,538 % (borne +0,893 pp vs LAST, +1,116 pp vs COUNT, +0,961 pp vs permutation), même score que la majorité connue de ce lot (pas preuve de même vecteur sans comparaison directe). 2019 53,337 % vs LAST 56,510 %. LTC récent MONO-TRAIN 54,257 % vs 51,533 % COUNT, borne +1,336 pp, mais négative vs LAST 53,245 %. Aucun transport validé. Mutualiser l'ordre peut stabiliser certaines probabilités, pas une amélioration de direction robuste. Aucune promotion, aucun nouveau seuil ou poids sélectionné après TEST. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
