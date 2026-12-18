# BTC — que permettrait une correction parfaite autour des rapports EIA ?

[Protocole](PROTOCOL.md) fixé avant lecture des résultats (`bcead286abb163701f9de1890891acf028299822`). 105 dates de publication WPSR (pas de valeurs de stocks ou de consensus). Début conservateur à 06:00 UTC le lendemain de chaque date ; ce n'est pas l'heure effective de publication. Les scores ci-dessous sont des **plafonds non causaux**, avec toutes les réponses déjà connues. Comparateur : décaler les fenêtres de 48 heures.

| Horizon | Fenêtre | Origines couvertes | Erreurs hausse / baisse | Plafond |
|---|---|---:|---:|---:|
| H+1 | 6 h après le début conservateur | 630 / 17 520 | 132 / 161 | 56,985 % |
| H+1 | Même fenêtre +48 h | 624 / 17 520 | 125 / 151 | 56,887 % |
| H+1 | 24 h après le début conservateur | 2 520 / 17 520 | 584 / 582 | 61,966 % |
| H+1 | Même fenêtre +48 h | 2 487 / 17 520 | 536 / 536 | 61,430 % |
| J+1 | 24 h après le début conservateur | 104 / 731 | 18 / 21 | 61,731 % |
| J+1 | Même fenêtre +48 h | 104 / 731 | 33 / 13 | 62,415 % |

Références : CUT 55,308 %, TWIN 56,317 %. Une intervention limitée à la fenêtre horaire de 6 h **ne peut pas** atteindre 60 %, même parfaite. La fenêtre de 24 h laisse mathématiquement de la place, mais il faudrait corriger au minimum **814 erreurs H+1 sur 1 166** ou **26 J+1 sur 39**, en privilégiant la classe qui contribue le plus et sans introduire une seule erreur. Le comparateur décalé dépasse aussi 60 % aux deux horizons et fait même mieux à J+1. Ce résultat valide une capacité de couverture, **pas** un signal propre à l'EIA, ni l'objectif. Il ne concerne pas la réaction immédiate dans les minutes suivant la vraie publication.

[Code](run.py), [métriques](metrics.json), deux exécutions identiques octet pour octet. Calcul exact par classe, mêmes traces gelées et aucun accès à la réserve 2022–26. Aucun nouveau modèle ou seuil.
