# Plafond de réparations du compte mondial et du menu des pairs

64 rejeux à parité exacte du lot 125, et 8 diagnostics/couples actif-fenêtre, ventilés par année. Pas d'ajustement nouveau, pas de réserve. Oracle au sens de choix de modèle connaissant la vraie réponse, sans modifier la règle ; **ce n'est pas une prédiction**.

| Cible | TEST | LAST | Oracle {LAST,COUNT} | Oracle {LAST,FULL} | Oracle tout menu | erreurs réparables (tout) | erreurs non couvertes | min réparations pour 60% (tout) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 53.830 % | 57.104 % | 64.550 % | 49 | 130 | 32 |
| ETH | 2019 | 56.510 % | 67.327 % | 63.642 % | 77.202 % | 76 | 83 | 13 |
| XRP | 2019 | 58.100 % | 68.982 % | 69.133 % | 77.210 % | 71 | 83 | 7 |
| LTC | 2019 | 53.709 % | 59.700 % | 63.228 % | 69.264 % | 57 | 112 | 23 |
| BTC | 2020–2021 | 57.362 % | 59.764 % | 61.272 % | 69.269 % | 86 | 229 | 18 |
| ETH | 2020–2021 | 55.271 % | 57.634 % | 60.660 % | 73.027 % | 133 | 198 | 32 |
| XRP | 2020–2021 | 56.684 % | 64.332 % | 64.187 % | 71.369 % | 106 | 212 | 23 |
| LTC | 2020–2021 | 53.245 % | 62.525 % | 60.961 % | 72.877 % | 143 | 200 | 47 |

**BTC 2020/21 :** même si on sait parfaitement conserver chacune des 16 réparations de COUNT et éviter ses 6 dégradations, le maximum avec LAST et COUNT est **59,764 %** (299 erreurs non couvertes). COUNT seul à 59,011 % a donc une réserve de gain limitée. FULL ajouté à LAST donne oracle 61,272 % (28 réparations), et le menu complet 69,269 % (86 réparations couvertes, 229 non couvertes). Au moins 18 réparations de poids de classe maximal suffisent mathématiquement à 60 % parmi celles disponibles si aucune dégradation n'est introduite. Pas de preuve qu'un sélecteur causal puisse isoler ces réparations ; ce nombre n'est pas une promesse. Les réparations propres à un seul expert dans menu complet se répartissent notamment entre les trois paires (11/19/8) et le retard (19), COUNT et FULL n'ayant pas de réparations exclusives ; un expert médiocre isolément peut contribuer à un oracle de diversité.

| BTC année | LAST | Oracle COUNT+LAST | Oracle complet | erreurs réparables (tout) | min réparations pour 60 % |
|---:|---:|---:|---:|---:|---:|
| 2019 | 51.005 % | 53.830 % | 64.550 % | 49 | 32 |
| 2020 | 59.651 % | 60.301 % | 70.271 % | 39 | 2 |
| 2021 | 55.642 % | 59.553 % | 68.581 % | 47 | 16 |

2019 le menu complet a également du potentiel rétrospectif (64,550 %, 49 réparations et 32 nécessaires), mais COUNT+LAST ne peut atteindre 60 %. 2021 le maximum avec COUNT est 59,553 %; l'oracle complet dépasse 60 %. L'idée oracle-first de Jason est ici directement discriminante : ne pas réparer indéfiniment un couple dont le plafond mathématique est sous la cible ; explorer l'information qui permet de choisir entre experts complémentaires **avant** de connaître la réponse, et rejeter si la seule manière de les sélectionner est l'oracle. Aucun choix de règle après lecture, aucune nouvelle promotion. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
