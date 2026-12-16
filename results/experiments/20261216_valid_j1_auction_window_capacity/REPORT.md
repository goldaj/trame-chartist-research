# VALID · La fenêtre d’adjudication ne concentre pas les erreurs de TWIN de façon répétée

| Plafond purement rétrospectif J+1 | 2020 | 2021 |
|---|---:|---:|
| Origines dans les fenêtres de trois jours | 33 | 36 |
| Erreurs TWIN dans ces fenêtres | 18 | 18 |
| Plafond en corrigeant toutes ces erreurs, sans aucun tort | 61,52 % | 60,56 % |
| Nombre **minimal**, dans les bonnes classes, pour atteindre 60 % | 12 / 18 | 16 / 18 |
| Plafond médian des fenêtres témoins | 60,48 % | 60,59 % |
| Témoins de calendrier aussi hauts ou plus hauts | 8,35 % | 56,33 % |

En 2021, l’oracle devrait saisir au moins **16 des 18** erreurs admissibles sans créer de tort. Pourtant, des fenêtres déplacées par semaines entières dans le même mois font aussi bien plus d’une fois sur deux. Les fenêtres couvrent 10 et 17 erreurs que le mode conditionnel ne corrige pas ; ce sont des occasions théoriques, **pas** des corrections produites par le contenu des adjudications. Ce dernier n’en a réalisé aucune dans le [pilote causal](../20261216_d1_auction_disagreement/REPORT.md). Les témoins conservent les blocs entiers, mais une fenêtre de 2021 ne peut pas être déplacée dans la cohorte disponible ; ce contrôle n’est pas un échantillon de confirmation.

L’intérêt est de dimensionner le problème : raffiner ce calendrier ne suffit pas. S’il faut poursuivre le signal de taux, préférer une information distincte et une publication précisément attestée plutôt que réutiliser ces mêmes 18 erreurs comme argument prédictif. Aucun ordre, aucun nouvel entraînement et réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json), commande : `PYTHONPATH=. python check.py auction_parent.py modal_parent.py frozen_loader.py repertoire_tresor`, avec les deux scripts parents et le chargeur déjà référencés.
