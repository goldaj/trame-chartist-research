# GRAM · Le total seul masque la première opposition entre donnée nouvelle et révision

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Deux entrées par publication (variation interne, révision du mois précédent) limitées à −1, 0, +1. Le parseur typé émet à la première opposition. Le parseur comprimé ne voit que la somme, égale à la variation entre deux premières éditions successives.

| Trois publications | Résultat exact |
|---|---:|
| Mots à deux champs | 729 |
| Mots qui émettent | 386 |
| Suites de totaux distinctes | 125 |
| Suites de totaux ambiguës quant à l’existence même d’une émission | 61 |
| Suites de totaux qui suffisent à certifier une émission | 0 |

Pour un mot qui contient `k` totaux nuls, il existe exactement **1 + 2k** issues : aucune émission, ou première opposition à l’un des `k` endroits avec l’un des deux sens. La preuve tient au choix `(0,0)` à n’importe quel total nul, qui a le même code comprimé que `(+1,−1)` et `(−1,+1)`. La règle qui clôt au premier zéro produit 127 faux événements, puis place encore 44 vraies émissions au mauvais bord. Les mêmes tests ont été exécutés pour les préfixes à une et deux éditions.

Ce n’est pas une affirmation que toute opposition de montants réels s’annule exactement, ni un gain de prévision. Pour les données macro, garder les **deux composantes originales** et le timestamp de disponibilité de l’édition. Si l’une manque, émettre « non qualifié » plutôt que « neutre ». Les [bulletins 2021](../20261215_world_cfnai_2021_vintage_chain/REPORT.md) établissent que les révisions existent, sans déterminer la distribution de cette fixture ni l’utilité prédictive d’un tel token.

Rejeu `node check.cjs`. Aucun prix, modèle ou score.
