# J+1 — Le feedback contextuel ne transporte pas

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). 48 évaluations sur six fenêtres, deux rejeux identiques, 288 fixtures de qualification, 116 préfixes. 90 réponses passées pour le choix ; seuils non ajustés. La classe du contexte ne révèle pas la prochaine réponse.

| Fenêtre | LAST | COUNT | GLOBAL | SIGN | COUNT-BIN | LAG | RECENT | ANTI | Activations BIN | Réparées / ajoutées BIN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 55,274 % | 51,334 % | 49,905 % | 48,245 % | 49,591 % | 48,410 % | 45,289 % | 173 | 66 / 52 |
| 2016 | 46,932 % | 54,954 % | 53,782 % | 53,214 % | 50,531 % | 47,042 % | 50,211 % | 46,886 % | 136 | 51 / 39 |
| 2017 | 53,403 % | 49,180 % | 51,898 % | 54,803 % | 52,161 % | 54,096 % | 54,604 % | 56,967 % | 78 | 27 / 24 |
| 2018 | 55,632 % | 51,347 % | 53,139 % | 52,111 % | 53,097 % | 53,191 % | 55,373 % | 55,052 % | 71 | 25 / 34 |
| 2019 | 48,995 % | 50,239 % | 54,246 % | 56,174 % | 49,675 % | 49,992 % | 47,797 % | 48,446 % | 126 | 55 / 53 |
| 2020–21 | 57,362 % | 52,992 % | 53,329 % | 55,529 % | 54,068 % | 55,771 % | 57,524 % | 56,939 % | 147 | 49 / 68 |

**Conclusion.** SIGN atteint 56,174 % en 2019 contre 48,995 % LAST (97 réparations, 71 dégâts, borne +1,045 pp), mais 55,529 % contre 57,362 % en 2020–21 (48/54, borne −3,571 pp). Le découpage COUNT-BIN plus fin donne 54,068 % récent, 147 activations, 49 réparations et 68 dégâts ; borne −5,351 pp vs LAST, −2,520 vs COUNT, −3,069 vs SIGN et −3,819 vs retard. Le témoin RECENT à masque identique atteint 57,524 % (+0,162 pp descriptif, borne −1,146 pp, 27/22), et ANTI 56,939 %. Plus de détails sur le contexte ne rend pas les réparations passées transportables. Le témoin retardé est meilleur que la règle récente. Pas de nouvelle promotion, aucun score à 60 % ; réserve fermée.
