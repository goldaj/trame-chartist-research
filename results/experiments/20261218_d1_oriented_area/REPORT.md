# BTC J+1 : aires orientées rendement–activité

**Pas de gain.** Le token mesure si le mouvement signé arrive avant ou après la concentration d'activité, via les aires entre trois trajectoires cumulatives : rendement signé, rendement absolu et rendement au carré, chacun normalisé. Les chronologies réelles ne battent pas le témoin permuté.

| Variante | Exactitude équilibrée | Corrections / erreurs ajoutées vs TWIN |
|---|---:|---:|
| TWIN gelé | 56,317 % | 0 / 0 |
| Statique seul | 55,909 % | 48 / 53 |
| Aires chronologiques | 52,778 % | 49 / 76 |
| Aires après permutation | 53,709 % | 96 / 115 |
| Aires après rotation de 12 h | 52,628 % | 50 / 78 |

Chronologique vs TWIN : −3,539 points, IC 95 % par semaine [−6,537 ; −0,728]. Perte distincte en 2020 (54,171 % vs 56,652 %) et en 2021 (51,779 % vs 55,698 %). La rotation conserve l'essentiel des voisinages horaires ; son score proche ne soutient pas l'idée que les heures de la journée aient apporté une information solide dans cette représentation.

[Protocole fixé avant exécution](PROTOCOL.md). 1 092 jours TRAIN 2017–2019, mêmes 731 jours MONITOR 2020–2021, trois historiques incomplets dans TRAIN, reproduction exacte des 731 labels à partir des prix. [Code](run.py) et [métriques](metrics.json). Réserve 2022–2026 non ouverte.
