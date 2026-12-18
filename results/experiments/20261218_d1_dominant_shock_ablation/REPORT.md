# BTC J+1 — retrait de l’impulsion dominante : résultat négatif

[Protocole](PROTOCOL.md) gelé avant score au commit `ef4c3fa05a056ae209db1e44928067e391f94035`. Le précontrôle de minuit UTC est passé sur les trois dates témoins. 1 092 origines TRAIN, 731 MONITOR (coupe 2020/21 selon dates de clôture de la banque), avec concordance des 731 cibles aux clôtures indépendamment relues. Pas de lecture de la réserve 2022–26.

| Bras | Total | 2020 | 2021 | Réparations / dégradations | Borne inf. 95 %, pp vs TWIN |
|---|---:|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — | — |
| Statique | 52,654 % | 53,444 % | 51,546 % | 87 / 98 | −6,074 |
| Dominant compressé | 51,003 % | 50,410 % | 51,465 % | 94 / 116 | −8,094 |
| Dominant masqué | 51,904 % | 52,582 % | 51,197 % | 96 / 112 | −7,265 |
| Aléatoire compressé | 51,018 % | 50,384 % | 51,573 % | 89 / 114 | −8,704 |

Le retrait de l’impulsion dominante est pratiquement à égalité avec le retrait aléatoire sur le total (−0,015 point), et ne bat pas le statique. Le masque sans retasser la trajectoire réduit l’écart, mais ne rattrape ni TWIN ni le statique. Ne pas promouvoir. Cela élimine cette représentation et ce correcteur, pas toute utilisation de chocs intrajournaliers.

Deux exécutions donnent le même JSON octet pour octet. Voir [code](run.py) et [métriques avec hashes d’entrées](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py ROOT BANK`, avec la même banque logique que le test des mèches. SHA-256 du code exécuté : `c8e2cfcba628ea76241927681ac381d30a62097e4b5b0d9222827aa6241d67ec` ; métriques : `bba9c234e61d2bc743bf12e17479ce04e29baa098a4cd2a922928e246c34540d`. Aucun prix ou poids individualisé publié.
