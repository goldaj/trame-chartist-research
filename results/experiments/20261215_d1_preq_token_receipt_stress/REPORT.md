# J+1 : retarder le dernier token réduit le gain exact ancien

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont et cohortes](../20261215_d1_preq_transition_only/REPORT.md). Les trois modes notent ensemble les mêmes 730 jours en 2018–19 et 731 jours en 2020–21.

| Intervalles J+1 | Figé → adaptation 2018–19 | Figé → adaptation 2020–21 |
|---|---:|---:|
| Clôture immédiatement disponible | 26,58 → 33,15 % | 29,82 → 32,56 % |
| Une heure de garde sur l’apprentissage seul | 26,58 → 33,01 % | 29,82 → 32,83 % |
| Même garde sur le token d’entrée | 27,26 → 29,04 % | 27,50 → 30,23 % |

En 2018–19, l’écart exact passe de **+6,58 points** à **+1,78** quand on retarde les deux voies (IC apparié [−1,64 ; +5,42]). Le gain de log-loss demeure en garde double (1,43136 → 1,38016), surtout via le signe probabiliste sur cette cohorte, mais la **direction équilibrée ne progresse pas** : adaptation en garde double **46,71 %**, contre **51,32 %** pour TWIN. En 2020–21, la garde double donne 51,53 % direction contre 56,32 % TWIN, et le gain exact reste incertain. Volume signé n’établit pas de gain de top-1 répliqué. Les deux voies immatures ont fait l’objet d’un test de mutation ; les champs OHLCV restent ceux du rejeu nominal. Cette heure de retard est un stress, pas une mesure de réception réelle. Réserve fermée.
