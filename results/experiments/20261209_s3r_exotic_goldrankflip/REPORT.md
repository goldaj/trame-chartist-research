# H1-821 · GOLDRANKFLIP : le classement de deux rendements peut changer sans changer leur signe

La frontière tombe à la première paire adjacente de rendements horaires dont l’ordre s’inverse si BTC est lu en once PAXG plutôt qu’en USDT. Par exemple deux hausses restent des hausses, mais la plus forte en USDT devient la plus faible en or. Les deux marchés doivent avoir une bougie horaire réellement échangée et close au point de grille ; aucun report de PAXG. Sur 11 114 fenêtres couvertes, 9 919 satisfont aussi le minimum d’entraînement mensuel et forment le lot de comparaison.

| Même lot, 9 919 heures | Heures avec coupe | Direction H+1 équilibrée |
|---|---:|---:|
| CUT | — | 54,250 % |
| Inversement de l’ordre | 63,97 % | 54,017 % |
| Or décalé de sept jours | 62,97 % | 54,094 % |
| Inversement du signe | 62,87 % | 54,117 % |
| Heure fixe | 100 % | 54,078 % |

Dans **20,23 %** des fenêtres, il y a inversion de classement mais aucune inversion stricte de signe parmi les rendements admissibles du témoin. La coupure en or réel diffère de la version retardée dans **68,83 %** des fenêtres en comptant les clauses ouvertes. Cela confirme une différence d’encodage, pas de prévision. L’écart à CUT est **−0,234 point** (IC mensuel [−0,589 ; +0,112]) ; sans gain établi non plus contre le témoin retardé. Sur les 43 800 origines, où CUT reste intact si PAXG ne peut pas être utilisé, 55,660 % contre 55,714 % CUT.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/goldrankflip_h1_821.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldrankflip_h1_821.py exotic821/a`. Archives spot [Binance Vision](https://github.com/binance/binance-public-data), [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), aucune série publiée ni commande de marché. Pas de PAXG avant cotation, pas de réserve 2022–26.
