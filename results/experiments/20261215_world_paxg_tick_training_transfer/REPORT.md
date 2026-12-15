# WORLD · Simuler un tick large ne rétablit pas la précision PAXG après la rupture

| Cible native PAXG H+1 | Avant (5 640 h) | Après (3 039 h) | 2021 complet (8 686 h) |
|---|---:|---:|---:|
| Constante | 50,00 % | 50,00 % | 50,00 % |
| Entrées et TRAIN natifs | 51,313 % | 51,786 % | 51,553 % |
| Entrées arrondies uniquement | 51,563 % | 51,773 % | 51,725 % |
| Étiquettes TRAIN arrondies uniquement | 51,764 % | 51,527 % | 52,251 % |
| Les deux arrondis | 51,444 % | 51,387 % | 51,988 % |

L'arrondi change 147 des 2 889 étiquettes TRAIN. L'arrondi des seules étiquettes augmente le score annuel de 0,698 point hors TRAIN, mais l'IC95 % inclut zéro (−0,202 à +1,520). **Après la vraie rupture, le gain BA s'inverse** : 51,53 % contre 51,79 % pour la référence native, malgré un meilleur Brier (0,24767 contre 0,24977). L’évaluation utilise toujours la cible native incluant les clôtures inchangées; les sept fenêtres traversant l'instant sont conservées en annuel seulement. Pas de “prix fin” inféré, pas de conclusion appliquée à l'or physique ni au BTC.

[Protocole](PROTOCOL.md) fixé à `0a3f9fde018c7648f5c2ea423be206cc2f3ae599`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_PAXG_H1`. Mutation, identité des observations entières et rejet des trous passés. Aucune réserve ni compte utilisé.