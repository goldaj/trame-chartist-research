# J+1 · Le premier signe de la veille ne prédit pas mieux la direction suivante

| Précision équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Premier signe, estimation TRAIN figée | 54,62 % | 54,40 % |
| Premier signe, mise à jour après clôture | 55,06 % | 55,70 % |
| Signe à midi, mise à jour | 57,13 % | 55,67 % |
| Ordre des extrêmes horaires, mise à jour | 56,09 % | 55,95 % |

Le [bit précoce](../20261216_gram_recovery_extrema_bit/REPORT.md) utile pour retrouver la coupe d’un parcours synthétique ne se transpose pas ici à la prédiction du prochain signe. Mis à jour après réponse, il donne **zéro correction et six torts** en 2020, aucune bascule en 2021. L’ordre des extrêmes en 2021 et le signe à midi en 2020 ajoutent chacun seulement deux corrections ; aucun témoin n’améliore directionnellement les deux lots. La meilleure borne inférieure absolue à 95 % est 53,67 % en 2020 et 52,79 % en 2021. Le témoin sans bit, réestimé par signe TWIN, bouge déjà la Brier sans changer aucune décision ; ne pas attribuer automatiquement ces écarts probabilistes au trajet.

Précontrôle UTC et mutation des labels à partir de la première clôture de 2021 sans effet avant celle-ci. Le bit d’ordre utilise les premières occurrences parmi les clôtures disponibles, pas l’ordre réel des ticks. Taille des échantillons, réutilisation des mêmes dates et faible nombre de décisions changées interdisent une généralisation. La réserve est intacte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis le dossier des entrées qualifiées.
