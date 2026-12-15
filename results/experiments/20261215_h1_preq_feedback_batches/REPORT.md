# H+1 — Traiter les retours accumulés du plus récent au plus ancien ne donne pas d’avantage établi

Deux stratégies, deux périodes et 17 520 heures appariées par période. Chaque groupe de six heures libère les mêmes étiquettes arrivées à maturité dans les deux bras comparés ; seul l’ordre de traitement change. Les deux bras font 17 515 mises à jour en 2018–19 et 17 514 en 2020–21, avec quatre mises à jour de moins que le bras nominal en toute fin de période.

| Période | Grammaire | Gelé (%) | En ligne nominal (%) | Lot du plus ancien (%) | Lot du plus récent (%) | IC95 % du delta récent−ancien (points) |
|---|---|---:|---:|---:|---:|---:|
| 2018–19 | Récurrence | 38.57 | 41.56 | 41.60 | 41.63 | -0.046 à 0.108 |
| 2018–19 | Mouvement | 38.62 | 41.71 | 41.77 | 41.79 | -0.068 à 0.121 |
| 2020–21 | Récurrence | 34.05 | 34.86 | 35.07 | 35.02 | -0.216 à 0.096 |
| 2020–21 | Mouvement | 34.22 | 35.05 | 35.15 | 35.13 | -0.154 à 0.120 |

Les quatre écarts du token exact sont inférieurs à 0,06 point en valeur absolue. La log-loss favorise légèrement les plus récents d’abord dans les quatre comparaisons, mais les quatre intervalles incluent zéro. La précision équilibrée du signe reste sous CUT sur les mêmes périodes : meilleur bras adaptatif 55,45 % contre 57,27 % en 2018–19 et 53,35 % contre 55,31 % en 2020–21. Ces références sont locales. Aucun gain du lot sur le bras nominal n’est établi ici (pas le contraste principal).

**Conclusion pratique :** la fixture montrait qu’un système fortement dépendant de l’ordre peut diverger ; le SGD testé avec ces labels n’en tire pas de gain reproductible. Garder l’ordre chronologique d’origine au sein d’un lot plutôt que l’optimiser. Ce stress diffère d’un retard des entrées du token, où le franchissement réel d’une fenêtre de contexte peut enlever de l’information. Aucune implication de production, de réserve ouverte, ni de performance financière.

[Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Depuis la racine du panel : `python check.py BASE.py NATIVE.py`, sources épinglées par les SHA Git dans le script.
