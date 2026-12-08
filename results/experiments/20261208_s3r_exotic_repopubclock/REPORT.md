# H1-494 REPOPUBCLOCK — date d’opération et date de publication SOFR

Sur 937 dates effectives du cache H1-405, la date effective suivante constitue une approximation de date de parution dans 936 cas. Elle correspond **aux quatre dates recoupées** :

| Opération | Publication recoupée | Source |
|---|---|---|
| 02/04/2018 | 03/04/2018 | [Première publication, méthodologie NY Fed](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) |
| 15/04/2019 | 16/04/2019 | [Guide ARRC de 2021, figure d’exemple](https://www.newyorkfed.org/medialibrary/Microsites/arrc/files/2021/users-guide-to-sofr2021-update.pdf#page=5) |
| 02/07/2020 | 06/07/2020 | [Avis de fermeture du 3 juillet](https://www.newyorkfed.org/markets/opolicy/operating_policy_200625) |
| 01/04/2021 | 05/04/2021 | [Avis de fermeture du 2 avril](https://www.newyorkfed.org/markets/opolicy/operating_policy_210303a) |

Sur les 936 transitions du cache : 728 de 1 jour, 13 de 2, 167 de 3 et 28 de 4. Le seuil de disponibilité **proposé** à 15 h New York correspond à 19 h UTC pour 645 lignes et 20 h pour 291. Il suit la fenêtre ordinaire de correction des taux et statistiques vers 14 h 30, précisée par la [NY Fed](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates), sans prétendre horodater l'arrivée du fichier. Deux lignes sans percentiles restent au calendrier, indisponibles pour une mesure des ailes ; le 29 décembre 2021 n'a pas de successeur dans le cache.

Ce test valide quatre dates, pas l'intégralité des millésimes ni des horaires. Une jointure H+1 nécessiterait un calendrier d'époque connu d'avance ou des heures archivées, avec exceptions et diffusion des statistiques contrôlées ; la ligne suivante d'un export rétrospectif n'est pas à elle seule une preuve de disponibilité. Aucune jointure BTC, aucun ajustement, réserve fermée.

[Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [code](../../../research/token_grammar/repopubclock_h1.py). Deux résultats identiques à l'octet et contrôle synthétique du changement d'heure.

```sh
python research/token_grammar/repopubclock_h1.py
```
