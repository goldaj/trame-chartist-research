# J+1 : le volume relatif permet-il de décider quelle paire écouter ?

714 jours WARM et 730/730 jours MONITOR couverts. La [spécification Bitstamp](https://www.bitstamp.net/api/) montre le champ OHLC mais n'en établit pas l'unité d'agrégation pour toute l'archive : on ne somme donc jamais les volumes de paires différentes. Chaque volume est converti en percentile dans sa propre distribution 2018–19 ; la moyenne sur 7 jours de l’écart de percentiles et le seuil médian TRAIN déterminent le choix à chaque origine. Le rang résiste à un changement d’unité constant, pas à une conversion variant avec le prix. Le modèle sélectionne le natif 63 fois (59 jours sur 366 en 2020, **4 sur 364** en 2021) (témoin retardé : 69), mais les experts ne contredisent l’un l’autre que 96 fois.

| Bras | 2020 | 2021 | 2020–21 | Corrigées / ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|---:|---:|
| TWIN | 56.696 % | 55.838 % | 56.403 % | 0 / 0 | 0.24645 | 0.00 |
| implied | 56.255 % | 55.983 % | 56.401 % | 39 / 42 | 0.24650 | -2.27 |
| native | 55.694 % | 54.238 % | 55.096 % | 16 / 27 | 0.24664 | -2.44 |
| equal | 55.547 % | 54.848 % | 55.397 % | 21 / 31 | 0.24653 | -2.85 |
| fresh | 56.579 % | 55.983 % | 56.552 % | 38 / 40 | 0.24653 | -1.81 |
| reverse | 55.369 % | 54.238 % | 54.946 % | 17 / 29 | 0.24660 | -3.09 |
| lag | 56.668 % | 55.703 % | 56.426 % | 38 / 41 | 0.24665 | -1.98 |
 
**Lecture :** le choix frais gagne 0,148 point vs TWIN sur le lot combiné, mais la borne est de −1,811 point et le Brier est moins bon. En 2021 il reproduit exactement le score du croisé seul. La rareté du choix natif sur cette période ne justifie pas de le forcer plus souvent.

La référence et la valeur de seuil ont été gelées avant MONITOR. Aucune sélection de règle ex post, aucun ordre, aucun accès à la réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json).
