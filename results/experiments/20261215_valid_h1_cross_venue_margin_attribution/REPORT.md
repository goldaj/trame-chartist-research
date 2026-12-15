# VALID H+1 — Le gain mélangé ne vient pas toujours des désaccords solides

L’audit rejoue à l’identique les cinq distributions par heure. Dans l’essai de sensibilité, déplacer potentiellement chaque seuil d’amplitude de **±1 point de base** laisse **320/542** désaccords nominaux robustes au premier semestre et **255/543** au second. Avec **±5 points de base**, seuls **44** et **20** restent certifiés. Ces amplitudes de perturbation sont des hypothèses, pas des erreurs de mesure observées.

| Contribution au gain de Brier de la fusion (×10⁻⁴), bande ±1 pb | 1er semestre | 2e semestre |
|---|---:|---:|
| Accord des deux comptes | +0,10 | **+1,46** |
| Désaccord robuste | +0,57 | −0,03 |
| Désaccord nominal non certifié | **+0,96** | +0,42 |
| Total non arrondi à la décomposition | +1,63 | +1,85 |

Quand les deux comptes s’accordent, leurs tables apprises séparément peuvent encore donner des probabilités différentes. Sur le deuxième lot, ces accords fournissent **79 %** du petit gain ; le désaccord robuste ne fournit aucun gain positif à ±1 ou ±5 pb. À ±2 pb, sa petite contribution positive récente a un intervalle qui contient zéro. Au premier lot, l’accord seul ne produit pas un gain établi. **Pas de règle de bascule suggérée à partir des seuls désaccords**, et aucune prévision de direction n’a changé. Calculs par strates, décomposition exacte et monotonicité vérifiées, plages et réserve inchangées. Rejeu au même emplacement que le parent : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT pilote.py` sous verrou VALID et un fil. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
