# J+1 — En décembre, le filtre DVOL ne change aucune direction

Le rejeu utilise les mêmes 85 dates TRAIN et les mêmes règles, sur **neuf jours de décembre** disponibles : sept entièrement couverts par le DVOL de décembre et deux utilisant aussi des bougies de novembre. Précontrôle UTC réussi.

| Règle | Jours éligibles | Changements | Réparées / dégradées | Bonnes réponses |
|---|---:|---:|---:|---:|
| TWIN | 0 | 0 | 0 / 0 | 7/9 |
| Concentration récente haute | 1 | 0 | 0 / 0 | 7/9 |
| Concentration retardée haute | 2 | 0 | 0 / 0 | 7/9 |
| Fusion DVOL à toutes dates | 9 | 1 | 1 / 0 | 8/9 |
| Règle complémentaire (non haute) | 8 | 1 | 1 / 0 | 8/9 |

L'unique correction tombe hors du filtre. La baisse de Brier du filtre récent est infime (0,23073 → 0,23038) et sans changement de décision. Un résultat sur neuf jours ne confirme ni n'invalide un avantage général ; surtout, ne pas promouvoir le bras complémentaire parce qu'il attrape un cas. Les pourcentages calculés dans le fichier de résultats ne sont pas des validations à 60 %. Aucun nouveau réglage, ni lecture de la réserve.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Tous les résultats](results.json).
