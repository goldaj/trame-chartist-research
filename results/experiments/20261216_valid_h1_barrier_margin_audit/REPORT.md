# VALID · Le supplément de probabilité de l’ordre vaut environ 2 % de la marge

Audit de l’ordre de franchissement sur les seules heures où les deux barrières ont été touchées avant la décision. Pas de nouveau modèle ni de seuil optimisé.

| Comparaison ordre réel vs sans ordre | 2020, 197 h | 2021, 149 h |
|---|---:|---:|
| Marge absolue médiane du modèle sans ordre | 4,59 points de probabilité | 4,90 points |
| Changement absolu médian en ajoutant l’ordre | 0,104 point | 0,083 point |
| Rapport médian par cas : changement / marge | 2,12 % | 1,51 % |
| Rapport au 95e centile | 21,74 % | 21,32 % |
| Cas rapprochés du seuil | 136 | 99 |
| Directions modifiées au seuil natif | 0 | 0 |

Ce n'est pas simplement un seuil mal placé : chacun des quatre décalages prédéfinis de ±0,5 ou ±1 point de probabilité sépare au plus **2 décisions en 2020 et 1 en 2021** ; leur exactitude n’a pas été calculée. Sur le sous-ensemble actif, la Brier ordonnée est **0,240984 / 0,242628** contre **0,240972 / 0,242652** sans ordre. Le signe du delta change d’une année à l’autre et les intervalles appariés recouvrent zéro, y compris face au témoin à l’ordre inversé. Cela ne justifie pas un balayage de seuil sur ce même lot. Aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Parent](../20261216_h1_excursion_barrier_order/check.py) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py barrier_parent.py frozen_loader.py` depuis la racine des entrées qualifiées.
