# J+1 — Les minutes les plus actives ne battent pas un témoin à même budget
Comparer sur les mêmes jours Bitstamp le vote en signe de toutes les minutes, celui des 144 minutes au volume le plus haut du jour et le témoin qui décale ces 144 indices de douze heures à l’intérieur du même jour entièrement clos.

| Précision directionnelle équilibrée | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Vote de toutes les minutes | 56,817 % | 51,417 % |
| Top 10 % par activité | 56,540 % | 50,949 % |
| Même nombre, indices décalés | **57,811 %** | 52,367 % |

Le top volume change la catégorie du vote sur 155 puis 132 jours, sans meilleur résultat directionnel. Il répare 35 puis 14 erreurs et en introduit 38 puis 31. Son Brier est plus mauvais que celui du témoin la première année (IC apparié négatif) et que celui de TWIN la seconde. Pas de raison de privilégier ces minutes selon ce test. Le témoin décalé ne gagne pas face au repère de manière répétée ; ce n’est pas un nouveau candidat.

Contrôles de journées UTC, empreintes et mutation future vérifiés. Volume d’activité, pas volume signé des transactions. Rejeu un fil sous verrou D1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
