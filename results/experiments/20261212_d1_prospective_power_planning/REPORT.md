# J+1 : dépasser 60 % sur un petit lot n’est pas établir 60 %

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. Le pilote a affiché **60,583 %** sur 147 journées, mais la règle de confirmation exige que la **borne inférieure** unilatérale à 95 % atteigne 60 % sur un lot indépendant. Le tableau est une approximation de planification à 80 % de puissance sous différentes performances vraies hypothétiques, pas une extrapolation du score observé.

| Performance vraie supposée | Jours à 80 % sous indépendance idéale | Jours calendaires si 90 % utilisables et corrélation interne hypothétique 0,10 par semaine |
|---|---:|---:|
| 60,583 % | 43 533 | 77 391 |
| 62 % | 3 687 | 6 554 |
| 64 % | 915 | 1 627 |
| 65 % | 583 | 1 037 |
| 67 % | 295 | 524 |
| 70 % | 142 | 253 |

Calcul : `[(z_0.95 × sqrt(p0×(1−p0)) + z_0.80 × sqrt(p1×(1−p1))) / (p1−p0)]²`, avec p0=0,60 et classes/rappels égaux pour simplifier. Les répétitions horaires ne se transforment pas en nouvelles observations quotidiennes. L’illustration avec corrélation ne fixe ni le comportement réel du marché ni la taille définitive. La validation devra utiliser des blocs chronologiques préfixés, et son interprétation dépendra de la stabilité de la série. [Référence originale sur la validation d'incertitude par blocs](https://doi.org/10.1214/aos/1176347265).

Conséquence : commencer par une comparaison hors période contre TWIN et le témoin de même durée, **sans appeler “confirmé” un point à 60 %**. Si la précision vraie dépasse à peine le seuil, même 1 000 journées peuvent ne pas suffire ; il faut aussi chercher un avantage plus net en parallèle. Aucun contrôle intermédiaire non préspécifié et aucune prolongation parce que le score est presque significatif. Le [rejeu opérationnel](../20261212_valid_erasure_frozen_pointwise/REPORT.md) a passé son contrôle causal ; collecte indépendante non lancée ici, réserves fermées.