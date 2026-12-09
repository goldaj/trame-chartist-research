# H1-820 · UNIQUEREPAIR — une seule bougie pourrait équilibrer les deux lectures

À chaque préfixe, on cherche si supprimer une unique bougie annulerait simultanément le déséquilibre de corps et de mèches. La frontière tombe au moment où le pivot devient unique, pas à l’heure passée de ce pivot. L’unicité n’est pas une simple recherche du premier pivot : elle réduit la fréquence des fermetures de 61,73 % à **37,45 %**, même si leur délai médian reste de 6 min. Le pivot trouvé est alors à la 4e minute médiane, plutôt qu’à la 2e si l’on autorise plusieurs solutions.

| Même MONITOR, 43 800 origines | Heures avec coupe | Direction H+1 équilibrée, TRAIN long |
|---|---:|---:|
| CUT | — | 55,714 % |
| Pivot unique corps + mèches, 1 min | 37,45 % | 55,678 % |
| Plusieurs pivots permis, 1 min | 61,73 % | 55,694 % |
| Pivot unique corps seul, 1 min | 4,68 % | 55,726 % |
| Pivot unique corps + mèches, 5 min | 18,37 % | 55,695 % |

Le bras principal change 72 décisions. Il gagne **+0,056 point** avec TRAIN 2013–16 (34 810 h) contre 2015–16 (17 417 h), mais IC [−0,031 ; +0,142]. Il reste **−0,036 point** sous CUT, IC [−0,072 ; −0,002] ; cette version ne passe pas. Le bras corps seul est un témoin : +0,012 point, IC mensuel descriptif [−0,076 ; +0,097], sans amélioration établie.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/uniquerepair_h1_820.py), [agrégats](metrics.json). 3 072 contrôles synthétiques par suppression exhaustive, deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/uniquerepair_h1_820.py exotic820/a`. Or prévu sur support apparié après cotation, réserve fermée, aucun ordre.
