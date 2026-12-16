# VALID — Le rythme Bitstamp–Binance converge, mais pas de toute l’histoire
Les battements sont détectés séparément sur les clôtures horaires complètes (Binance reconstitué par 60 minutes), puis appariés aux mêmes origines. Le témoin est le token Binance de 24 h plus tôt, sur les mêmes dates.

| Novembre | Origines appariées | Même token | Même token si Binance décalé | Sept battements tous aux mêmes heures |
|---|---:|---:|---:|---:|
| 2017 | 654 | 23,09 % | 9,48 % | 3,36 % |
| 2018 | 575 | 21,57 % | 11,13 % | 3,83 % |
| 2019 | 503 | 38,77 % | 8,35 % | 14,91 % |
| 2020 | 642 | 61,21 % | 10,28 % | 35,20 % |
| 2021 | 634 | 70,19 % | 12,30 % | 60,09 % |

Même le dernier battement exact passe de 52,29 % en 2017 à 89,91 % en 2021 ; la mesure comporte donc une composante propre à la source ou à la période. Le décalage 24 h est un témoin de proximité temporelle, pas un test de prédiction. On ne peut attribuer l'écart de périodes à la qualité des données ou à la structure du marché sans autre contrôle. L'alignement brut ne justifie pas de considérer deux places BTC comme observations indépendantes. Aucun score de cible, aucun prix diffusé, réserve fermée.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Accord des champs et empreintes](results.json).
