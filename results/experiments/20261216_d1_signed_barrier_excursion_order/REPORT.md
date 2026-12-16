# J+1 — Le premier franchissement n’améliore pas le lendemain

Même cible sur 366 jours de 2020 et 365 de 2021 ; 708 jours d’amorce. On ne relève les franchissements de ±0,5 % qu’aux clôtures minute du jour déjà terminé.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Correcteur par côté et déplacement signé | **57,765 %** | 51,751 % |
| Ensemble de barrières touchées | 56,777 % | 53,677 % |
| Avec premier franchissement | 56,198 % | 50,641 % |
| Ordre présent, support apparié | 54,434 % | 51,779 % |
| Ordre de la semaine précédente, même support | 55,230 % | 51,806 % |

Les deux barrières ont été touchées sur 222 puis 287 jours. Les deux dates espacées d’une semaine qualifient ensemble sur 139 puis 223 jours. À support identique, le bit d’ordre réel ne bat pas le décalé dans aucun lot et ses intervalles de différence incluent zéro. Avec toutes les excursions, ajouter l’ordre coûte 0,58 puis 3,04 points par rapport à les décrire sans ordre (intervalle par mois en 2021 [−6,13 ; −0,01], exploratoire et non corrigé pour la multiplicité). Le Brier ne s’améliore pas de façon répétée. L’ordre peut décrire une trajectoire sans aider à anticiper la direction à la clôture suivante ; ce seuil et ce correcteur ne sont pas retenus.

Précontrôle UTC (dont changements d’heure), empreintes des séries et mutation du label futur réussis. Rejeu un fil sous verrou D1 par `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
