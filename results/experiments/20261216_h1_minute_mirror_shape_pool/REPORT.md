# H+1 — Le miroir réduit le vocabulaire, pas l’erreur directionnelle

Six déplacements de dix minutes dans l’heure passée, scores équilibrés sur 8 760 mêmes heures par année et 8 756 exemples d’amorce train. Comparaison avec correcteur identique, départ de CUT, mémoire de 30 jours et clôtures disponibles seulement.

| Bras | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | **53,807 %** |
| Correcteur par côté seul | 56,497 % | 53,603 % |
| Forme signée | 55,963 % | 53,320 % |
| Forme mutualisée avec son miroir | 55,702 % | 53,276 % |
| Forme miroir triée (ordre détruit) | 56,589 % | 53,133 % |

Mutualiser réduit les codes observés de 182 à 115 en 2020 (−36,8 %) et de 138 à 73 en 2021 (−47,1 %). Mais la précision baisse par rapport à la forme signée les deux années ; face à CUT, ΔBA −1,129 point, intervalle apparié mensuel [−1,908 ; −0,343], puis −0,531 point [−1,759 ; +0,611]. Le Brier du miroir se dégrade face à CUT dans les deux lots. L’ordre ne bat pas non plus le témoin trié sur les deux lots. Ces tests portent sur une mutualisation des résidus, pas sur l’utilité de stocker une forme et son bit de polarité séparément sans les fusionner au décodage.

Empreintes du parent et des données, clôtures et mutation du futur vérifiées. Rejeu depuis le dossier contenant `input/` par `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
