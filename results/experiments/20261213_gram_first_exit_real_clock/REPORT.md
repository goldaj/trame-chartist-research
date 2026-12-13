# Première sortie : la minute efface le côté à seuil fin

Journée Binance BTC/USDT au comptant du 15 novembre 2021 : 1 305 209 exécutions, identifiants contigus, 287 fenêtres de cinq minutes, première fenêtre exclue faute d’ancre. [Règles gelées](./PROTOCOL.md), [script](./check.py), [résultats et SHA-256](./metrics.json). Les quatre fixtures passent. Aucune prévision, aucun modèle ajusté.

| Barrière en points de base | Fenêtres avec sortie | Cause ambiguë à 1 ms | 100 ms | 1 s | 60 s |
|---:|---:|---:|---:|---:|---:|
| 1 | 287 | 0 | 0 | 6 | 116 (40,42 %) |
| 5 | 270 | 0 | 0 | 0 | 14 (5,19 %) |
| 10 | 211 | 0 | 0 | 1 | 5 (2,37 %) |
| 20 | 88 | 0 | 0 | 0 | 1 (1,14 %) |

À 1 pb, 116/287 cas garantissent l’existence d’une sortie mais pas le sens de la première sortie si l’on ne connaît que les extrêmes de la minute. La clôture du paquet arrive alors en médiane 56,461 s après la première sortie archivée ; ce retard géométrique ne mesure pas un délai de réception. À 20 pb l'ambiguïté est rare mais seuls 88/287 intervalles contiennent un franchissement : la hausse du seuil change aussi la couverture. Une cause unique à 1 ms ne signifie pas que l'ordre ou la réception de tous les trades est connu historiquement.

Les barres sont ancrées à la clôture selon les identifiants archivés ; la conclusion est conditionnelle à cette ancre. Les deux extrêmes d’une minute reflètent ici l’agrégation exacte des mêmes trades ; elle ne permet pas de substituer l’ordre open-high-low-close ou open-low-high-close à l’ordre réel. Pour une grammaire qui dépend du premier côté, conserver un symbole « sortie certaine, cause inconnue » et le comparer à un témoin qui ne retient que l’existence ; surtout ne pas réutiliser un token affirmatif obtenu en regardant les deux extrêmes avant la fin de minute. Répliquer sur les autres journées gelées avant d'étendre aux jeux d’apprentissage ; le témoin synthétique unitaire et la singularité de cette journée ne prouvent aucun gain prédictif.

Rejeu : `python check.py BTCUSDT-trades-2021-11-15.zip`. Le script vérifie le ZIP officiel épinglé, ne publie ni prix ni prévisions par cas, et distingue horloge des exécutions et ordre de réception.
