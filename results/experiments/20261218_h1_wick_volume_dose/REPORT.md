# H+1 BTC — synchronisation des mèches et du volume : défavorable

[Protocole figé](PROTOCOL.md) avant calcul, commit `5bac52d0b9b27fb8efe6eabff9f58db5c409f88e`. TRAIN : 26 277 h de 2017–19 ; MONITOR historique exploratoire : 17 520 h de 2020/21, mêmes étiquettes attestées avec les clôtures minute. Réserve 2022–26 fermée.

| Variante | BA 2020/21 | BA 2020 | BA 2021 | Corrections / dégradations | Borne basse gain (points) |
|---|---:|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | 0 / 0 | 0 |
| Statique | 54,959 % | 56,495 % | 53,420 % | 386 / 432 | −0,605 |
| Mèches et volumes alignés | 54,951 % | 56,432 % | 53,465 % | 399 / 446 | −0,601 |
| Témoin, volume décalé | 55,037 % | 56,643 % | 53,430 % | 399 / 431 | −0,528 |

L’alignement réel ne gagne ni contre CUT, ni contre le socle, ni contre le décalage. Ne pas promouvoir. Les volumes OHLCV ne renseignent pas la direction des échanges. Résultat non confirmatoire, sans interprétation en rendement.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine minute BTC> <archive CUT gelée privée>`. Deux sorties JSON identiques ; SHA-256 du code `b663ac9dd7e19d48b672aca54f242dd0cbe323175496ebc197e7883a5e47d01e`, agrégat `8dd959f4556befa4eb0a5138b75b53d0b8db4786c987721ad012d4f721135cba`. [Agrégats et empreintes des entrées](output.json).
