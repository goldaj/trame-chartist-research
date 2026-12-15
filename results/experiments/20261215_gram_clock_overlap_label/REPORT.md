# GRAM · Deux cibles aux mêmes fréquences peuvent diverger une fois sur deux

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Deux horizons glissants également longs, log-rendements C+L et C+R : cœur commun C, bord gauche L, bord droit R. Chacun a **40 % de hausses** dans les trois fixtures, pourtant les jours en hausse ne sont pas nécessairement les mêmes.

| Rapport des deux bords | Désaccord total | Désaccord lorsque les deux rendements sont non nuls |
|---|---:|---:|
| Identiques | 0/25 | 0/20 |
| Indépendants dans la grille | 40/125 = 32 % | 20/80 = 25 % |
| Opposés | 12/25 = 48 % | 8/16 = 50 % |

- `C=0, L=+1, R=−1` et le miroir `C=0, L=−1, R=+1` ont le même mouvement agrégé sur l’union des fenêtres (zéro) et permutent les deux cibles. Les comptes d’étiquettes seuls ne détectent pas cela.
- **Condition exacte :** avec la convention « hausse si strictement positive », le désaccord apparaît quand les deux bords se placent de part et d’autre de −C, valeur frontière incluse côté non-haussier. Si le cœur domine strictement les deux bords, le signe ne peut pas changer ; zéro violation. Lorsqu’on monte d’une unité le cœur absolu, la divergence du contrôle indépendant décroît : 12/25 à 0, 20/50 à 1, 8/50 à 2. C’est une grille didactique, pas une loi de marché.
- Pour [USD/JPY](../20261215_world_usdjpy_two_close_clocks/REPORT.md), poursuivre la comparaison sur fenêtres **de même durée réellement contiguës** avant d’attribuer l’écart aux bords ; les jours de week-end ou transitions horaires peuvent changer la durée. Pour TRAME, pas de filtrage sur le désaccord réalisé et pas d’ingestion des tranches futures. L’intérêt est de nommer la cible et de diagnostiquer après coup, pas de fabriquer un token à partir d’une réponse.

Rejeu `node check.cjs`. Aucun prix, modèle ni score prédictif.
