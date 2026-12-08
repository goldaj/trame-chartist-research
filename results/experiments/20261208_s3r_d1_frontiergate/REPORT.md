# D1-401 FRONTIERGATE — choisir une grammaire sur ses désaccords passés
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/frontiergate_d1.py) · [Agrégats](metrics.json)

Les dix modèles de [D1-400](../20261208_s3r_d1_frontier400/REPORT.md) rendent 704 jours admissibles à un choix (sur 731 en désaccord et 1 826 au total). La règle choisit effectivement un autre modèle sur 318 jours : son recul n'est donc pas dû à l'inactivité.

| Bras | Exactitude équilibrée | Brier | Corrigées / dégradées vs TWIN |
|---|---:|---:|---:|
| Choix selon les 120 jours passés | 52,953 % | 0,248151 | 146 / 172 |
| Choix avec fenêtre retardée | 52,335 % | 0,248113 | 126 / 162 |
| Vote majoritaire | 54,080 % | 0,247767 | 30 / 38 |
| TWIN | 54,521 % | 0,247736 | 0 / 0 |

Écart vs TWIN −1,567 point, IC 95 % par mois [−3,624 ; +0,340] points. L'écart avec la fenêtre retardée est incertain. Ce test n'établit pas que choisir le modèle sur ses derniers succès aide. Les candidats et les cibles restent inchangés ; aucune nouvelle référence et réserve 2022–26 fermée.

Rejouer en Python 3.12.16 avec les archives privées de D1-400 : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/frontiergate_d1.py daily401/a`. Fixtures et horodatages vérifiés. Deux répétitions exactes ; SHA-256 agrégat `8526f3552f0c88a5899b65017f378824b0aef8a756b2680c5c6672721fae59f3`, archive privée `10c83f51616023bba40e18b3a43c19d72bb1e547c21e45404069b2ac258e9d0d`.
