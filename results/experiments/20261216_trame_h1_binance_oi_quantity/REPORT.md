# BTC H+1 avec l’intérêt ouvert : panel arrêté avant calcul

Le [protocole gelé](PROTOCOL.md) exige au moins quatre jours d’entraînement avec les deux archives Binance vérifiables. **Zéro des six jours d’entraînement est admissible** : les six archives de bougies sont intègres, mais Binance ne fournit pas le fichier de contrôle de l’intérêt ouvert pour ces six dates. Deux nouvelles interrogations d’en-tête ont renvoyé explicitement HTTP 404 les 8 janvier et 22 février 2020 ; ce n’est pas une preuve d’absence pour les journées non testées. Aucune archive d’intérêt ouvert n’a été lue, aucune date n’a été remplacée et aucun score n’a été calculé. MONITOR et réserve non lus.

| Jour UTC | SHA-256 de la bougie 1 h |
|---|---|
| 2020-01-08 | `a9d03df175b614047df87a46ee0c6324f7737cbf54a7535dead91963021fd3ce` |
| 2020-01-15 | `e11d6f3976e4ae0ebb6872517e66bcb0d0a629074f8804c5e920a2edc6e0393a` |
| 2020-01-22 | `905875ccefcf43595b46b75c609fcffb6e4fdeeea6a3358ff5731e2b9bcdfe4a` |
| 2020-02-08 | `8a2c033053edab54a5bb8497d1fc68d4ecc139cb4ec5090c6aca85ddae6c1a6b` |
| 2020-02-15 | `e06e73a8be1a1b496086ef396f60b2d0cdf76ed9fdc71a1ed291f3e0d9b205c8` |
| 2020-02-22 | `92c6e9419cb9eefc4217075a4a36a24b33badcfffc7f6164ec2fd12df234801c` |

[Collecteur utilisé](fetch.py) : `python3 fetch.py /chemin/archives 0`. L’exclusion est une conclusion de couverture, pas un résultat prédictif. Une expérience différente peut fixer une période d’entraînement qualifiée fin 2020 et une nouvelle cohorte chronologique, sans recycler ce protocole rétroactivement.