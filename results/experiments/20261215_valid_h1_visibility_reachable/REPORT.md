# VALID · À marge franchissable, le graphe reste sous le témoin

Le [premier témoin](../20261215_valid_h1_visibility_novel_corrections/REPORT.md) pouvait placer ses bascules dans toutes les heures. Si on conserve au contraire la magnitude de la correction du graphe apprise sur TRAIN et si on ignore seulement son signe, le seuil CUT est franchissable sur **809/8 759 heures en 2020** (9,24 %) et **755/8 759 en 2021** (8,62 %). Ces masques contiennent **232/3 583** puis **210/3 871** des erreurs de CUT que personne dans le menu ne répare. Toute bascule réellement produite appartient au masque et les probabilités gelées sont reproduites sans écart.

| Année | Nouveautés réelles | Témoin toutes heures (moyenne) | Témoin restreint au seuil franchissable (moyenne) | Gain d’oracle réel / témoin restreint |
| --- | ---: | ---: | ---: | ---: |
| 2020 | 55 | 163,24 | 103,70 | +0,627 / +1,183 point |
| 2021 | 42 | 165,61 | 90,01 | +0,479 / +1,028 point |

Le témoin conserve le nombre de bascules dans chaque semaine et chaque sens de CUT. Parmi les cellules avec une bascule, 18/106 et 20/104 ont un nombre de réparations forcé avec le masque. La probabilité unilatérale d’atteindre ou dépasser le résultat réel est égale à 1 à la précision calculée, même dans le masque. **La petite amplitude explique une partie du déficit, pas sa disparition** : le graphe reste sous le témoin même parmi ses heures praticables. Cela ne change ni les scores réels ni les 221 et 206 dégradations rapportées auparavant.

Rejouer au checkout TRAME avec `PYTHONPATH=. python check.py <audit de nouveauté épinglé> <pilote GLD horaire> <lecteur archive GLD> <archive sponsor> <calendrier> <graphe H1>`. Aucun accès à la réserve ni fichier individuel publié.