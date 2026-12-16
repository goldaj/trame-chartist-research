# J+1 · Le volume et l’amplitude se concentrent presque à la même heure

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Décalage réel des centres de volume et d’amplitude | 56,65 % | 55,70 % |
| Volumes décalés circulairement de huit heures | 56,16 % | 55,14 % |
| Même découpage sans volume | 56,89 % | 55,70 % |

Le volume réel change la catégorie sur **90 et 75 jours** par rapport au témoin décalé, mais il ne change **aucune décision TWIN**. Les deux centres temporels sont à moins d’environ trois heures sur 361/366 et 355/365 jours ; la bande centrale couvre donc **98,63 % et 97,26 %**. La Brier s’améliore légèrement face à TWIN brut, sans avantage sur le témoin sans volume dans les deux lots. La translation provoque des bascules au lieu de révéler un apport du volume réel.

Conclusion : ne pas resserrer la bande sur ces mêmes dates pour faire apparaître un gain. Ce token est trop concentré pour servir de déclencheur avec cette règle. Précontrôle UTC et mutation des résultats futurs passés, réserve intacte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
