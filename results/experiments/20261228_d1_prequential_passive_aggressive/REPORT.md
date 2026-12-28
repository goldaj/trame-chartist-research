# Apprentissage passif-agressif après chaque clôture — J+1

**Verdict : l'apprentissage en ligne améliore certains décodeurs faibles, sans battre LAST.** 48 évaluations, 32 fixtures formule, JS 6375 ms. [Protocole](PROTOCOL.md) gelé dans `5276de745ccee779b8612f0bcde73dc00edebb89`, [code](run.js), [agrégats](metrics.json). Une seule prédiction par origine, label révélé puis update, jamais prévision révisée. Huit bras identiques en support, scores de marge non calibrés.

| DEV | LAST | PA-LAST-FROZEN | PA-LAST-ONLINE | PA-RICH-FROZEN | PA-RICH-ONLINE | AVG-FROZEN | AVG-ONLINE | PA-DELAY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 50.000 | 48.987 | 50.008 | 51.253 | 48.747 | 50.508 | 51.552 |
| 2016 | 46.932 | 53.068 | 51.813 | 55.586 | 53.883 | 53.361 | 51.374 | 53.883 |
| 2017 | 46.597 | 46.597 | 48.647 | 52.052 | 51.792 | 51.269 | 50.701 | 51.792 |
| 2018 | 44.368 | 50.000 | 51.873 | 47.151 | 50.873 | 47.479 | 48.027 | 49.787 |
| 2019 | 51.005 | 51.005 | 48.863 | 53.880 | 54.611 | 53.265 | 53.564 | 54.910 |
| 2020–21 | 57.362 | 50.000 | 57.037 | 52.517 | 54.160 | 51.086 | 52.364 | 54.184 |

BA en %, TRAIN chronologique. Sur 731 jours 2020/21, PA-LAST-ONLINE57,037 vs gelé50,000, borne +3,830 pp, mais LAST57,362 reste devant (−2 correctes nettes, borne−0,701 pp). PA-RICH-ONLINE54,160 vs même gelé52,517 (+16 nettes, borne−0,556 pp), DELAY54,184 (+16 nettes), AVG-ONLINE52,364 vs AVG-FROZEN51,086 (borne+0,206 pp), tous inférieurs à LAST. PA-RICH met à jour 681/731 marges, contre 680 pour DELAY (dernier label non utilisé), pas un événement rare. En 2018 le PA-RICH-ONLINE améliore son gelé de +3,721 pp, borne+0,403, mais aucun gain stable sur les mêmes comparaisons. L'instant de retour du label peut aider le mauvais décodeur, sans rendre la représentation prédictive au-delà du meilleur témoin. Pas de choix après DEV ni nouvelle validation. TWIN non apparié, réserve fermée, aucune promotion.
