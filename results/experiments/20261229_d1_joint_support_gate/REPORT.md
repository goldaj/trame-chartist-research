# J+1 : la distance conjointe ne rend pas les corrections plus fiables

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). Deux replays identiques, 10 fixtures, 116 contrôles de préfixe. Six fenêtres ; 48 évaluations prédictives, 18 oracles diagnostiques. Aucune réserve.

| TEST | LAST | VOTE | JOINT | MARGINAL | EUCLID | JOINT-LAG | Bascules JOINT / MARG / EUCLID |
|---|---:|---:|---:|---:|---:|---:|---|
| 2015 | 44,059 | 47,863 | 47,099 | 48,014 | 46,917 | 48,162 | 130/94/72 |
| 2016 | 46,932 | 50,375 | 50,375 | 51,630 | 50,375 | 50,375 | 157/134/157 |
| 2017 | 53,403 | 47,705 | 48,781 | 49,640 | 50,209 | 49,072 | 150/158/146 |
| 2018 | 55,632 | 53,861 | 54,399 | 54,399 | 54,399 | 54,978 | 134/134/134 |
| 2019 | 48,995 | 51,785 | 51,785 | 54,197 | 53,898 | 51,785 | 183/143/132 |
| 2020–21 | 57,362 | 52,064 | 52,995 | 53,277 | 54,353 | 52,766 | 293/271/210 |

En 2020–21, JOINT 52,995 % contre LAST 57,362 %, 130 réparations/163 dégâts, borne −8,089 pp. Le seuil rejoint 293 des 307 bascules du vote malgré la fraction CAL de 75 %, en raison des états discrets et égalités de seuil ; résultat de transport, pas appariement exact. MARGINAL 53,277 % (121R150D), EUCLID 54,353 % (94R116D), JOINT-LAG 52,766 %. JOINT-INVERSE ne choisit que 14 bascules et fait 3R11D, 56,430 %, sous LAST. Oracle JOINT75,165 % non prédictif. En 2019, MARGINAL54,197 % et EUCLID53,898 % dépassent LAST48,995 % avec bornes +0,437/+0,537 pp, mais pas de transport ; JOINT reproduit VOTE cette année, sans preuve de gain. En 2018 JOINT, MARGINAL et EUCLID sont identiques : discrétisation peut annuler la différence géométrique. Aucun bras promu. Prochaine étape : tester en continu avant quantification sur mêmes entrées et masques, avec un budget d'activation fixé à l'avance ; ne pas sélectionner après les TEST.
