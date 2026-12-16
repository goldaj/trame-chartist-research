# H+1 — Pondérer les années à chaque réponse n’apporte presque rien
Deux lots Bitstamp de 17 519 heures, trois références figées entraînées en 2016, en 2017 ou sur 2014–17. La prévision d'amplitude mélange leurs distributions, puis recalcule les poids à chaque nouvelle réponse connue. Les seuils de la vraie classe restent les mêmes. Le contrôle par altération du suffixe passe.

| Décodeur | Moyenne uniforme, Brier 2018–19 / 2020–21 | Poids sur 24 h | Poids sur 720 h |
|---|---:|---:|---:|
| Histogramme | 0,205850 / 0,204191 | 0,205840 / 0,204187 | 0,205850 / 0,204191 |
| Linéaire | 0,207526 / 0,203870 | 0,207447 / 0,203845 | 0,207503 / 0,203868 |

Le linéaire pondéré gagne seulement **0,038 % et 0,012 %** de perte relative face à la moyenne, malgré des intervalles descriptifs sous zéro. Il **ne bat pas le décodeur entraîné sur 2016 seul** sur les mêmes deux lots, et le gain exact face à la moyenne est de moins de 0,02 point. Les experts sont trop proches pour attribuer un avantage de taille utile à ce routage. Pas de nouvelle règle de direction ni ouverture de réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
