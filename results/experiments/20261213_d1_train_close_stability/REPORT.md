# J+1 — garder seulement les directions TRAIN stables dégrade la prévision

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Sur TRAIN uniquement, la classe doit tenir pour les 16 paires de clôtures des quatre dernières heures à l’origine et à la fin de la journée cible. Le modèle garde 67,39 % à 68,58 % des jours d'ajustement selon le pli. Les **1 826** cibles clôture à clôture, le seuil natif et la métrique restent inchangés.

| Même MONITOR | Précision équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN complet | 54,521 % | 0,247736 | — |
| Témoin : même effectif, classe et trimestre | 52,576 % | 0,248396 | 206 / 213 |
| Filtre : 16 paires concordantes en TRAIN | 47,380 % | 0,257699 | 431 / 538 |

La perte ne se résume donc pas à avoir moins d'exemples : le témoin de même taille et composition classe/trimestre demeure **5,196 points** au-dessus du filtre. Le lot ne permet pas de dire si la cause est l'amplitude, la volatilité, leur corrélation avec le contexte ou la façon de choisir les dates dans chaque strate. Le résultat ne réfute pas d'autres traitements de l'incertitude ; il écarte ce retrait binaire et cette règle fixée. Pas de réglage supplémentaire sur les dates de comparaison. Précontrôle UTC, TWIN exact et deux replays exacts. Aucune réserve ni ordre.