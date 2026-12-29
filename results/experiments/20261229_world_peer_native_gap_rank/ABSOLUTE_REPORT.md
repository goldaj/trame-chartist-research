# Bornes absolues sur les 304 évaluations gelées

[Protocole](ABSOLUTE_PROTOCOL.md) · [Code](absolute_bounds.py) · [Agrégats](absolute_metrics.json).

**304/304 BA reproduites exactement**, 16 fichiers SHA vérifiés, deux reprises identiques octet pour octet (5,510 et 4,741 s). SHA-256 de la sortie complète : `1af8e73518e3568210ca042f5d9d0085f4bbdf96f07bf1dfcb2eefd980abefd9`. Aucune réserve ni nouvel entraînement de candidat : le code rejoue les paramètres du parent. Rééchantillonnage circulaire par blocs de 30 jours, 1 000 réplications, mêmes graines et indice 50 que les comparaisons appariées.

**1/304 BA nominales atteint 60 % ; 0/304 bornes absolues atteint 60 %.** PEER-GAP-LAG BTC 2020–21 : 60,080 %, borne absolue **57,071 %** (−2,929 points de l'objectif). LAST : 57,362 %, borne 53,972 %. COUNT : 57,365 %, borne 54,901 %. BODY-POS : 59,335 %, borne 56,348 %. L'amélioration appariée de GAP-LAG face à LAST n'implique pas que sa performance absolue soit à 60 %. La fenêtre 2019 et le transport H1 ne confirment pas ce témoin. Les huit maxima de borne sont présentés à titre descriptif, sans sélection de modèle.

| Actif | Fenêtre | Bras (max. borne) | BA % | Borne % |
|---|---|---|---:|---:|
| BTC | 2019–2019 | DUR-LAG | 54,195 | 50,524 |
| BTC | 2020–2021 | PEER-GAP-LAG | 60,080 | 57,071 |
| ETH | 2019–2019 | DUR-LAG | 57,000 | 54,257 |
| ETH | 2020–2021 | DURATION | 57,634 | 55,194 |
| XRP | 2019–2019 | DUR-MAX | 59,065 | 55,579 |
| XRP | 2020–2021 | PEER-GAP-MAX | 58,046 | 55,059 |
| LTC | 2019–2019 | VOL-ROT | 56,892 | 53,820 |
| LTC | 2020–2021 | DUR-ROT | 54,849 | 52,201 |

Diagnostic post-hoc, non ajusté pour les comparaisons multiples, sur périodes réutilisées. Les 304 bornes sont conservées, y compris les résultats négatifs. Aucun nouveau score prédictif ou lot ajouté au compteur ; aucun modèle sélectionné, aucune promotion.
