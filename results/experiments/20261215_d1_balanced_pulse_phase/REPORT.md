# J+1 · Un rythme régulier des hausses ne donne pas de gain directionnel

Le token compare l'ordre des hausses horaires à un motif idéal où le **même nombre** d'impulsions serait réparti aussi régulièrement que possible. Il garde d'abord la distance à cet idéal, puis l'emplacement des impulsions dans le cycle. Le témoin en rotation décale cet emplacement de six heures déjà observées, sans modifier la répartition des signes ni réapprendre le modèle.

| Précision équilibrée sur mêmes origines | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | **56,70 %** | **55,84 %** |
| TWIN + résumés 6h et comptage des hausses | 54,81 % | 52,05 % |
| + distance au rythme équilibré | 55,13 % | 52,59 % |
| + phase | 52,71 % | 52,31 % |
| Même modèle de phase, décalé de six heures | 55,57 % | 52,27 % |

La distance améliore légèrement le bras de comptage, mais reste en dessous de TWIN. La phase existe sur 342 puis 343 fenêtres, sans que cela se traduise par un gain. En 2020, la phase décalée fait nettement mieux que la phase vraie ; en 2021 les deux sont proches. Le token complet corrige 7 puis 6 erreurs et en crée 22 puis 19, Brier inférieur en qualité à TWIN les deux années. Aucune raison de régler la rotation sur ces résultats.

1 092 cibles TRAIN 2017–19, mêmes intervalles et dernières closes t−1h. Le motif, sa période fondamentale et le traitement des phases ex æquo passent des fixtures pour toutes les densités ; le test UTC et le retrait des valeurs futures passent. Aucun accès à la réserve ni export par date. Rejeu avec les mêmes arguments et lecteurs épinglés que [le modèle conjoint](../20261215_d1_first_cross_joint/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques et IC](metrics.json).