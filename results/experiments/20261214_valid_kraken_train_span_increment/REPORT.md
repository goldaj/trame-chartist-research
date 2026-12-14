# VALID : davantage d’années, plus ou moins de réparations réellement nouvelles ?

Comparaison 2021 à support commun. Les candidats Kraken sont les bras synchrones préfixés, pas les meilleurs scores ex post. Le placebo glisse les changements d'un seul bras dans les blocs fixes mois et sens de la référence.

| Horizon / entraînement | Support | Changements | Réparations inédites vs trois familles | Inédites même après l’autre bras Kraken | Placebo inédit p05 / médiane / p95 | Plafond connu après réponse (%) |
|---|---:|---:|---:|---:|---:|---:|
| H1 / short2019 | 8293/8759 | 596 | 111 | 92 | 201.75 / 219.5 / 238 | 61.589 → 62.854 |
| H1 / long2017_19 | 8293/8759 | 459 | 85 | 66 | 162 / 177 / 195 | 61.589 → 62.565 |
| D1 / short2019 | 345/364 | 125 | 9 | 9 | 9 / 14 / 18 | 83.729 → 86.209 |
| D1 / long2017_19 | 345/364 | 69 | 9 | 9 | 8 / 12 / 16 | 83.729 → 86.233 |

Les deux bras Kraken réunis ajoutent 177 réparations H+1 (19 dans les deux) et 18 J+1 (0 dans les deux). Le plafond n’est pas un score de prévision, et les candidats H+1 et J+1 utilisent leurs propres définitions de support et de venue. Pas d’accès à la réserve ni de recalibrage. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json) · [six premières sources](../20261214_valid_recent_families_exact_oracle/REPORT.md), suivies des deux rejeux [H+1](../20261214_h1_pulse_sync_kraken_early_transfer/replay.py) et [J+1](../20261214_d1_kraken_pulse_sync_early/replay.py).
