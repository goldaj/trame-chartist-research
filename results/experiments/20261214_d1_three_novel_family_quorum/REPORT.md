# J+1 : quorum fixe des nouvelles familles

TWIN 55.838 % sur 364 jours, dont 348 couverts par les trois experts. Les règles basculent à chaque origine admissible, sans voir la réponse et sans délai ou seuil mensuel.

| Règle | Changements | Réparées / ajoutées | Score | Borne à 5 % du gain (points) | Témoin p05 / médiane / p95 (%) |
|---|---:|---:|---:|---:|---:|
| at_least_1 | 236 | 104 / 132 | 47.816 % | -14.010 | 43.968 / 46.167 / 49.053 |
| exactly_1 | 109 | 47 / 62 | 51.697 % | -8.799 | 48.399 / 51.148 / 53.896 |
| at_least_2 | 127 | 57 / 70 | 51.957 % | -6.640 | 48.659 / 50.858 / 53.057 |
| all_3 | 25 | 9 / 16 | 53.908 % | -4.671 | 52.809 / 54.458 / 55.558 |

Les témoins conservent les mêmes nombres de changements par mois, par sens de TWIN et jour de semaine UTC. Le plafond de 84,267 % de l'oracle des trois ne correspond à aucune règle évaluée en temps causal. Aucune sélection de quorum sur 2021 ni validation indépendante. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json) · [sources des trois modèles](../20261214_valid_recent_families_exact_oracle/REPORT.md). Réserve fermée.
