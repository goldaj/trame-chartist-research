# H+1 : le détour OHLC disparaissant à l’agrégation ne bat pas CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 43 800 origines communes, 43 809 TRAIN, OHLCV BTCUSD Bitstamp, même socle exactement reproduit. Préfixe et retrait d’une bougie contrôlés ; pas de déduction de l’ordre des premiers contacts H/L.

| Encodage | Précision équilibrée | Brier |
|---|---:|---:|
| CUT | 55.714 % | 0.245642 |
| shape | 55.543 % | 0.245837 |
| close | 55.558 % | 0.245835 |
| gross | 55.465 % | 0.245847 |
| certificate | 55.531 % | 0.245819 |

**Conclusion.** Différence de bornes 55,531 %, soit −0,183 point face à CUT (IC95 hebdomadaire apparié [−0,408 ; +0,024]) ; 1 222 réparations mais 1 257 dégradations. Le témoin fondé sur les clôtures fait nominalement mieux (écart certificat −0,026 pt, IC [−0,134 ; +0,086]). Le certificat améliore nominalement la borne brute de +0,067 pt, sans exclure zéro ([−0,021 ; +0,154]) ni passer le seuil face à CUT. Aucune promotion.

Les deux quantités OHLC sont des bornes sur des trajets compatibles, pas un historique de trajectoires observées ; leur différence quantifie ce que l’agrégation fait perdre à ce certificat particulier. Elle n’est pas, en général, la différence de trajets réels. Rejeu CPU un fil depuis la racine des données qualifiées via `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Réserve fermée.
