# VALID — l'horloge réelle ne bat pas une horloge déplacée

Sur les mêmes 26 280 heures, le plafond **58,477 %** des seuils choisis après coup par année et heure UTC ne dépasse pas les horloges artificielles. Les témoins conservent les mêmes paires marge CUT/cible, le même nombre de seuils et le même nombre de cas à chaque heure. Seule la phase assignée change.

| Horloge | Médiane des plafonds | Témoin ≥ horloge réelle |
|---|---:|---:|
| Rotation par jour | 58,563 % | 100/128 |
| Rotation par semaine | 58,515 % | 82/128 |

Avec un seul seuil par année, plafond 56,305 %. L'écart apparent d'environ 2,17 points en ajoutant 24 seuils annuels ne peut donc pas être attribué à la vraie heure UTC sur ce lot. Ce contrôle est différent du [décalage de labels](../20261214_h1_clock_threshold_ceiling/REPORT.md), qui effaçait aussi le signal de CUT. Une rotation constante par année reproduit strictement l'enveloppe, comme prévu. Pas de test causal, pas de seuil choisi, pas de réserve.

Reproduction : `python valid_clock_rotation_keeps_cut.py` depuis la racine des sorties gelées. Correction de sérialisation d'un entier NumPy uniquement ; calcul et critères inchangés.
