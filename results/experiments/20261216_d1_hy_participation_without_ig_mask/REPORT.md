# D1 — Retirer le masque IG augmente la couverture, pas la fiabilité

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Côté TWIN seul, résidus après clôture | 52,130 % | 53,156 % |
| HY : rotation volume/OI | 51,550 % | 53,237 % |
| HY : changement d’intérêt ouvert | 52,755 % | 51,792 % |
| HY : deux signes conjoints | 52,841 % | 49,359 % |
| HY : deux signes, édition retardée | 55,230 % | 54,266 % |
| HY : deux signes, ancien masque IG | 53,755 % | 49,359 % |
| HY : rotation, ancien masque IG | 54,617 % | 53,237 % |

Le nombre d’origines utilisables monte de **178 à 366 en 2020** sans IG ; pas de changement de couverture en 2021. Le ratio sous l'ancien masque reproduit exactement la direction du test antérieur. Plus d’origines ne suffit pas : le modèle conjoint répare/dégrade **23/38** puis **14/37**, dégrade le Brier les deux ans et fait moins bien que son retard. Le masque seul n’explique donc pas la faiblesse du signal HY seul.

Horloge CFE conservatrice mais pas vérifiée par des éditions historiques ; UTC et traitement du volume zéro passés. Les résultats utilisent toujours toutes les origines au dénominateur avec repli TWIN, pas des pourcentages calculés sur les seuls jours où la série est présente. Aucune réserve ni optimisation. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
