# Phase de lobe : peu de fermetures survivent au stress de quantification

[Protocole](PROTOCOL.md) · [Code](check.js). Pour un lobe de longueur n et amplitudes aᵢ, le moment est Σ(2i−n+1)aᵢ. Avec ±0,5 indépendant sur chaque aᵢ, le rayon d'incertitude exact vaut 0,5Σ|2i−n+1|. Chaque extrême est atteint en choisissant le signe du coefficient, pas besoin de simuler le bruit. Toutes les valeurs doublées sont entières.

| Longueur | Phases nominales non nulles | Signe certifié | Signe inverse atteignable |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 6 | 2 | 0 |
| 3 | 18 | 6 | 0 |
| 4 | 72 | 20 | 42 |
| 5 | 204 | 48 | 120 |

Accord avec le contrôle exhaustif sur **9 330 coins d'incertitude**. Sur les **162** fermetures nominales à deux lobes de longueur 3, **18 (11,11 %)** restent strictement opposées à tous les coins. Les autres peuvent atteindre zéro au moins dans un lobe, sans renversement pour cette longueur. Une variante robuste peut émettre un symbole « indéterminé » au lieu de choisir l'un des signes ; cela changerait la couverture et le délai, à comparer à fréquence appariée. Ce calcul ne dit pas que les amplitudes du pilote H1 avaient cette erreur, ni n'explique son score à lui seul. Aucun marché, pas de nouveau score ni de promotion.