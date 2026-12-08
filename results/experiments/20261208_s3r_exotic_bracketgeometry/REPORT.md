# H1-691 BRACKETGEOMETRY — éloignement des plages où surviennent les extrêmes

[Protocole](PROTOCOL.md) gelé avant l'essai (8cbef4dd49a691a5b900cee2aa1150a94ead1a68). Une extension unique de [H1-682](../20261208_s3r_exotic_extremabracket/REPORT.md), motivée par ses corrections distinctes dans [H1-690](../20261208_s3r_exotic_repairextension/REPORT.md). Sur six blocs de 10 minutes clos avec une garde de deux minutes, première/dernière minute du haut et du bas forment deux intervalles ; encoder leur écart signé **si disjoints**, longueur inclusive de leur intersection et écart de centres (pas une preuve d'ordre). Témoin : rotation commune de 3 minutes, marges de corps/amplitude inchangées. Le bras strict de H1-682 est reproduit **exactement par origine**. 10 429 blocs sans ordre strict au sens de H1-682 ; la rotation modifie 164 461 signatures de bloc sur les fenêtres ajustables.

| Variante | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| base | 55,714 % | 0,245642 | 0 / 0 |
| center | 55,644 % | 0,245585 | 666 / 699 |
| cross | 55,640 % | 0,245590 | 720 / 756 |
| edge | 55,627 % | 0,245592 | 650 / 691 |
| margins | 55,648 % | 0,245597 | 490 / 521 |
| rotated | 55,550 % | 0,245576 | 648 / 722 |
| strict | 55,638 % | 0,245602 | 741 / 779 |

**Pas de gain.** 55,640 % contre 55,638 % strict, 55,644 % pour le seul centre et 55,714 % CUT. La géométrie modifie 676 décisions face au témoin strict, mais leur différence n’est que de +0,002 point avec IC apparié mensuel [−0,127 ; +0,134] point. Contre CUT : −0,074 point [−0,237 ; +0,112]. Le Brier nominal du témoin rotatif est meilleur que celui du candidat, donc pas d’attribution simple. 43 800 origines, dont 43 056 ajustables, repli CUT ailleurs.

Fixtures : deux intervalles de même signe strict mais d’écarts différents, égalités bornées à la minute, mutation future hors fenêtre. Manifeste M1, référence et code épinglés dans les [métriques](metrics.json), Ridge résiduel mensuel, 20 h d’embargo et 720 TRAIN minimum. Deux replays exacts (métriques et archives privées), 35,43 s au total à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bracketgeometry_h1.py exotic691/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
