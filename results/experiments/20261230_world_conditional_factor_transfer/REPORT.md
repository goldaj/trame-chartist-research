# Factorisation conditionnelle transférable

[Protocole préenregistré](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 200/200 BA parent identiques; 96 nouvelles évaluations, 296 au total. 16 SHA, 256 fixtures parent et 28 nouvelles, 188 préfixes; deux replays 9,116 et 8,833 s, SHA identique `98dc795fe2e011f5e94efa3f1baa85b3a69a5170a47fb6e05f21b5242534fff7`.

| BTC 2020–21 | BA | Borne delta LAST | Changements |
|---|---:|---:|---:|
| LAST | 57.362 % | 0.000 pts | 0 |
| COUNT-NATIVE | 57.365 % | -1.952 pts | 79 |
| FACT-NATIVE-SUM | 57.353 % | -2.982 pts | 93 |
| FACT-NATIVE-MEAN | 57.059 % | -1.688 pts | 43 |
| FACT-NATIVE-SUPPORTED | 57.362 % | 0.000 pts | 0 |
| FACT-POOL-SUM | 56.896 % | -4.015 pts | 174 |
| FACT-POOL-MEAN | 56.921 % | -3.951 pts | 170 |
| FACT-POOL-SUPPORTED | 56.786 % | -2.303 pts | 54 |
| FACT-MATCH-SUM | 52.238 % | -9.215 pts | 398 |
| FACT-MATCH-MEAN | 58.450 % | -1.190 pts | 101 |
| FACT-MATCH-SUPPORTED | 57.362 % | 0.000 pts | 0 |
| FACT-SHIFT-SUM | 58.419 % | -1.646 pts | 115 |
| FACT-SHIFT-MEAN | 58.443 % | -1.130 pts | 75 |
| FACT-SHIFT-SUPPORTED | 59.011 % | 0.609 pts | 22 |

Le pool de 444 lignes couvre davantage de facteurs (509/731 pour les trois simultanément, contre 481 natif et apparié) mais ne transforme pas ce support en gain. POOL-SUPPORTED 56,786 %, 25 réparations/29 dommages, borne −2,303 pts contre LAST et −4,111 contre SHIFT. MATCH-MEAN 58,450 % (52R49D) reste négatif aux bornes LAST, COUNT et SHIFT. Sur 2019, MATCH-MEAN 48,561 %. Le natif SUPPORTED et l'appariement SUPPORTED reproduisent exactement LAST sur les deux fenêtres BTC. Le seul des 96 bras dont la borne delta LAST est positive est **SHIFT-SUPPORTED BTC récent**, 59,011 %, 16 réparations toutes classe 1 et 6 dommages classe 0, borne +0,609 contre LAST mais −0,231 COUNT; contrôle décalé, pas hypothèse. Le maximum de tous les bras est également un contrôle décalé : XRP 2019 59,201 %, borne absolue 55,124 %. 0/96 ≥60 % nominal, 0/96 bornes positives LAST et COUNT. Factoriser suffit à éviter les cellules jointes vides mais ne fournit pas en soi d'information indépendante. Ne pas retuner les poids de fusion sur MONITOR. Aucune promotion, réserve intacte. Limite : les tokens partagent les mêmes trois pairs et ne sont pas indépendants; les labels de différents actifs au même jour ne constituent pas des observations indépendantes. Les scores ne sont ni rendement ni recommandation.
