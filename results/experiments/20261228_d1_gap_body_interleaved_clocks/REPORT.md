# Deux horloges intercalées écart/corps J+1 : frontières indépendantes, aucun gain robuste

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 60 évaluations historiques, 39366 tests de mode et 157464 contrôles de préfixe et reflet (deux propriétés chacun), 578/636 frontières exactes du gap et du corps reproduites par le témoin croisé. Chaque flux décide de sa propre frontière à partir du cumul déjà observable ; le token synthétise les deux dernières émissions et leurs indicatrices de fraîcheur sans réécriture.

| Fenêtre | LAST | GAP-ONLY | BODY-ONLY | ASYNC | SYNC-FIX4 | GAP-CLOCK | BODY-CLOCK | ASYNC-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 44,591 % | 48,912 % | 51,701 % | 50,938 % | 52,666 % | 49,941 % | 50,887 % |
| 2016 | 53,068 % | 49,038 % | 52,244 % | 51,832 % | 52,436 % | 48,114 % | 50,046 % | 48,159 % |
| 2017 | 46,597 % | 46,500 % | 51,811 % | 49,116 % | 52,343 % | 52,913 % | 52,777 % | 51,804 % |
| 2018 | 44,368 % | 51,700 % | 49,614 % | 51,026 % | 50,087 % | 45,924 % | 50,556 % | 49,919 % |
| 2019 | 51,005 % | 50,388 % | 50,778 % | 50,606 % | 53,049 % | 50,592 % | 49,376 % | 49,809 % |
| 2020–21 | 57,362 % | 54,305 % | 54,220 % | 51,586 % | 47,299 % | 48,221 % | 50,210 % | 49,707 % |

En 2020/21, gap 131 émissions, corps 136. Fraîcheur par origine : 496 sans clôture, 104 corps seul, 99 gap seul, 32 simultanées ; 592/731 tokens ASYNC différents de FIX4, 381 de GAP-CLOCK, 369 de BODY-CLOCK, 427 de ASYNC-LAG. ASYNC 51,586 % vs LAST 57,362 %, −37 bonnes réponses nettes, borne −10,044 pp. Il bat GAP-CLOCK (48,221 %, borne +0,187 pp) mais pas BODY-CLOCK ou SYNC-FIX4 de manière établie, et aucun bras ne bat LAST. Les témoins croisés isolent réellement le contenu d'un flux sur les frontières de l'autre. AGE-DIFF 52,934 % en2018 vs LAST44,368 %, borne+4,034 pp puis 53,744 % récent sous LAST ; pas de transport. Les deux canaux ne sont pas indépendants au sens statistique (g+b est le net connu). La preuve de frontières distinctes n'est pas une preuve de prévisibilité.

Aucune promotion, aucun ajustement sur résultats, réserve 2022–2026 fermée. CUT/TWIN descriptifs non appariés, aucun prix ou décision individuelle publié.
