# GRAM — Deux écarts égaux ne font pas un épisode partagé s'ils se succèdent

[Protocole](PROTOCOL.md) 5313d40. `python check.py`, **11 contrôles réussis**. Découpage sur grille de clôtures, échéance technique à la clôture suivante pour une paire incomplète. Les retards s'expriment en ticks fictifs, sans preuve sur les horloges des exchanges.

- Pics synchrones : un épisode partagé. Exactement les mêmes pics décalés d'une clôture : zéro épisode partagé, mais deux alertes pour le témoin « au moins une place ».
- Avec 11–12 pb puis 8 et 7 pb, l'hystérésis garde l'épisode sur trois clôtures ; le seuil instantané n'en garde qu'une. Une des places revenue à 5 pb clôt l'épisode.
- Une confirmation reçue deux ticks plus tard n'est pas visible avant l'arrivée ; arrivée à l'échéance ou donnée absente = censure, non une observation de parité. Modifier le futur ne change pas le préfixe.

C'est une segmentation et non un score BTC. Première vérification réelle à mener sur l'intersection des cotations **directes**, pas en donnant un vote indépendant à l'agrégat [qui peut réutiliser les mêmes données](../20261212_world_usdt_constituent_dependency/REPORT.md). Réserve fermée.
