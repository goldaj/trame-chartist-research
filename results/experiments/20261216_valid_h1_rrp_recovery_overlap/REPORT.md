# VALID · ON RRP ne distingue pas les bonnes heures de bascule

| Corrections oracle en plus de CUT et de la restitution | 2020, 123 rapports / 4 248 h | 2021, 113 rapports / 3 840 h |
|---|---:|---:|
| Ratio ON RRP courant | 108 | 161 |
| Ratio retardé | 118 | 147 |
| Âge seul | 116 | 196 |

L’oracle connaît la bonne direction. En ajoutant le ratio courant son plafond augmente de 60,385 à 62,908 % en 2020, puis de 62,529 à 66,717 % en 2021. Malgré ce supplément, **35,25 % et 80,08 %** des placements témoins font au moins aussi bien. Le témoin préserve opération par opération le nombre de bascules par sens CUT et par statut de désaccord avec la restitution. Les strates déterministes représentent 338/406 et 294/414 pour le ratio courant. En 2021, même l’âge seul offre plus de corrections théoriques que le ratio. Le test ne tranche pas si un autre usage du calendrier serait informatif ; il ne valide pas le placement horaire spécifique.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), commande `PYTHONPATH=. python check.py frozen_recovery.py frozen_rrp.py frozen_parent.py frozen_loader.py nyfed_2019_2021.json`. Scores natifs reproduits, aucun ajustement ni réserve ouverte.
