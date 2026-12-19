# Précédence sur Bitstamp : résultat de représentation, échantillon partiel

[Protocole](PROTOCOL.md) · [Code](check.py). Les deux archives H1 et les premières douze heures M1 ont été récupérées pour le 12 août 2019 et le 4 février 2020. Les deux secondes demi-journées M1 ont expiré sans réponse. **24/48 heures** cohérentes et **192/384 masques** évaluables, tous entre 00:00 et 12:00 UTC. Sur les blocs complets : zéro écart OHLCV, contradiction ou écart de projection. Deux exécutions identiques.

| Jour | Masques exécutés | Premier contact fixé, ordre riche encore ambigu sans parent | Ambiguïtés riches avant/après parent |
| --- | ---: | ---: | ---: |
| 2019-08-12 | 96 | 29 | 71 → 18 |
| 2020-02-04 | 96 | 35 | 65 → 12 |

En total, **64/192 (33,33 %)** : connaître le premier contact ne fixe pas toujours le second. Le parent réduit l’ensemble compatible riche dans 115/192 cas, contre 42/192 pour la projection. Une fois le bon parent utilisé, aucun cas « premier contact fixé, précédence riche ambiguë » n’est resté sur ces demi-journées ; 30 sorties riches ambiguës restent sous d’autres configurations. Ce n’est ni un taux de panne, ni une preuve de transport sur les journées entières, ni un gain de prévision. L’heure de réception historique n’est pas attestée.

Les contrôles ont utilisé les fichiers Bitstamp natifs `h.json` et `a.json` de chaque jour, paramétrés comme dans le protocole. SHA-256, ordre H1 et M1 du matin :
- 2019-08-12 : `e093bc4b6a68a55f5b6e66af2874e325c7068f7a72d8345a0b680338c702d680` et `0bbcd4b7a538b05342821d77caa44dfe04417460a7002383e6bf7b8ba86238ce`.
- 2020-02-04 : `21f89090a454305b90a5272b3b84fe7240c32416e4a592069ecac080833c93c4` et `3a45aed6cbd827da526c692e7e2efd7b2cfa72504960e636cdbb83b75a0d680e`.

Aucune prévision, clôture individuelle ou donnée de réserve publiée.
