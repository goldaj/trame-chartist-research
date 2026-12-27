# Collision de mots H+1 : plus de données, même problème de mémorisation

Protocole [préenregistré](PROTOCOL.md) au commit `5e10bd83541bdefc25b81c58e514d3e1f1cf8830`. 8725 TRAIN 2018, 2858 TEST en deux segments de1429 heures 2019. 5 ajustements, 10 oracles des données, 1280 oracles permutations séparés, deux sorties identiques (SHA-256 résultat natif `0661d0cdfd271634aaeda0e499203d6622714d3cd90779d3b4999b057e99837e`), fixture exhaustive oracle PASS. Cible réelle BTC/USD prochaine heure. Données Bitstamp natives épinglées ; aucun accès réserve.

| Longueur | BA causale % | Oracle libre % | Placebo i.i.d. p95 % | Placebo bloc p95 % | Oracle support ≥20 % | Origines admissibles | Inédites TRAIN |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 55,987 | 55,987 | 52,136 | 51,785 | 55,987 | 2858 | 0 |
| 2 | 55,987 | 55,987 | 52,066 | 52,345 | 55,987 | 2858 | 0 |
| 4 | 54,973 | 56,047 | 53,560 | 53,970 | 56,047 | 2858 | 0 |
| 8 | 53,644 | 63,375 | 62,814 | 62,482 | 56,605 | 312 | 0 |
| 12 | 49,518 | 86,122 | 86,577 | 86,874 | 55,987 | 0 | 346 |

**Mot8 :** plus de données que J+1, 255 cellules TEST sans singleton, 312/2858 origines admissibles. L'oracle libre63,375 % dépasse les deux placebos descriptifs p95 (62,814 et62,482), mais l'oracle restreint56,605 % reste sous les placebos restreints p95 (56,742 et56,695). Le modèle causal53,644 % (302 réparations/372 dégradations, borne−3,636 pp), sous LAST55,987. Le signal de réversion simple est présent (mot1 oracle et causal identiques), pas de gain incrémental confirmé pour mémoire plus longue.

**Mot12 :** oracle86,122 % contre permutation par blocs86,874 % et i.i.d.86,577 %, 1287/1958 cellules singleton, 346 origines inédites TRAIN, aucune admissible≥20. Causal49,518 %, 533 réparations/728 dommages, borne−8,398 pp. Même diagnostic de mémorisation que J+1 malgré beaucoup plus d'observations. Les permutations conservent les tailles de cellules ; par blocs elles conservent également motifs intra-journée, mais détruisent le couplage futur et n'offrent pas de p-value. Aucun 60 % confirmé. STOP sur cette famille de longueurs sans nouvelles dates indépendantes ou nouvelle information.

[Code](runner.py) · [Métriques](METRICS.json). CUT gelé 55,308 % seulement descriptif, vecteur absent, dates différentes.