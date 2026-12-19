# RBA 2020 : l’heure UTC varie ; la date d’effet n’est pas l’annonce

[Protocole gelé](PROTOCOL.md). Les [12 annonces de l’archive 2020](https://www.rba.gov.au/monetary-policy/int-rate-decisions/2020/) concordent avec les 12 dates du lendemain dans la [table officielle des taux](https://www.rba.gov.au/statistics/cash-rate/). L’archive indique 14 h 30 heure locale pour les communiqués. Le [procès-verbal du 18 mars](https://www.rba.gov.au/monetary-policy/rba-board-minutes/2020/2020-03-18.html) spécifie le lendemain à 14 h 30 AEDT pour cette réunion exceptionnelle.

| Annonce en 2020 | Date d’effet indiquée | Heure UTC nominale |
|---|---|---|
| 02-04 | 02-05 | 03:30 |
| 03-03 | 03-04 | 03:30 |
| 03-19 | 03-20 | 03:30 |
| 04-07 | 04-08 | 04:30 |
| 05-05 | 05-06 | 04:30 |
| 06-02 | 06-03 | 04:30 |
| 07-07 | 07-08 | 04:30 |
| 08-04 | 08-05 | 04:30 |
| 09-01 | 09-02 | 04:30 |
| 10-06 | 10-07 | 03:30 |
| 11-03 | 11-04 | 03:30 |
| 12-01 | 12-02 | 03:30 |

- 6 dates à 03 h 30 UTC, 6 à 04 h 30 UTC. Un horaire fixe à 04 h 30 UTC retarde six annonces d’une heure et n’en anticipe aucune par rapport à l’horaire nominal.
- Indexer l’annonce à 00 h 00 UTC la rendrait visible à tort sur **54 origines H+1 entières** : 6 × 4 + 6 × 5. Les trois baisses (3 et 19 mars, 3 novembre) représentent 12 de ces 54 origines. Ce nombre mesure l’exposition à une fuite d’horloge, pas un effet de marché.
- Ne pas supposer que le nouveau taux est déjà en vigueur à l’annonce. Pour J+1, joindre le communiqué à sa disponibilité avant la décision ; conserver la date d’effet comme champ distinct, sans lui inventer d’heure.

[Rejeu de l’agrégat](replay.mjs), sur dates transcrites des sources. Horaires annoncés, pas de preuve de réception effective ; aucune estimation d’effet ni backtest. Réserve 2022–26 non utilisée.