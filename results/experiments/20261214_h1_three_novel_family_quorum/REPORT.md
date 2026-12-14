# H+1 : quorum de trois familles, sans voir les réponses

CUT 53.813 % sur 8759 heures, dont 8358 couvertes par les trois experts. Les règles basculent à chaque origine admissible, sans délai ou seuil mensuel.

| Règle | Changements | Réparées / ajoutées | Score | Borne à 5 % du gain (points) | Témoin p05 / médiane / p95 (%) |
|---|---:|---:|---:|---:|---:|
| at_least_1 | 1413 | 687 / 726 | 53.338 % | -1.223 | 51.825 / 52.470 / 53.070 |
| exactly_1 | 966 | 477 / 489 | 53.652 % | -0.631 | 52.396 / 52.830 / 53.361 |
| at_least_2 | 447 | 210 / 237 | 53.499 % | -0.722 | 52.974 / 53.385 / 53.750 |
| all_3 | 111 | 61 / 50 | 53.943 % | -0.123 | 53.531 / 53.726 / 53.897 |

Les témoins conservent les mêmes nombres de changements par mois, par sens de CUT et quart de journée UTC. On n'a appris ni un seuil de quorum, ni un arbitrage sur ces heures. Le diagnostic d'oracle détaillait la concentration d’erreurs, il ne disait pas que les modèles sauraient en corriger plus qu’ils n’en ajoutent. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json) · [sources des trois modèles](../20261214_valid_recent_families_exact_oracle/REPORT.md). Réserve fermée.
