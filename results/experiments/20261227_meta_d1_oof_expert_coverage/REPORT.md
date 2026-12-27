# Bibliothèque d'experts : la complémentarité se transporte, pas le vote

Protocole préalable [09ac442](https://github.com/goldaj/trame-chartist-research/commit/09ac442854a4d25e7c03fbf8846ab3100a73657d). 18 experts déjà définis × 6 fenêtres = 108 ajustements/rejeux ; 1 826 décisions OOF 2015–19, 731 décisions 2020/21. 13 signatures OOF uniques (cinq doublons retirés sur OOF, pas sur TEST). Fixtures et deux calculs identiques : PASS. Source et cohortes inchangées, aucune réserve, aucune donnée Binance.

| Bibliothèque | Couverture oracle OOF % | Oracle 2020 % | Oracle 2021 % | Oracle 2020/21 % | Vote 2020/21 % | Borne basse Δ vote vs LAST pp |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 49.750 | 59.651 | 55.642 | 57.362 | 57.362 | 0.000 |
| FULL | 96.269 | 95.164 | 95.388 | 95.281 | 52.193 | -9.071 |
| COVER2 | 80.080 | 86.639 | 85.047 | 85.923 | 57.362 | 0.000 |
| TOP2 | 72.113 | 73.692 | 68.023 | 70.700 | 57.362 | 0.000 |
| COVER3 | 88.894 | 93.393 | 92.368 | 92.900 | 50.850 | -10.023 |
| TOP3 | 81.214 | 80.421 | 79.713 | 80.037 | 53.069 | -7.649 |
| COVER4 | 93.091 | 93.865 | 93.443 | 93.654 | 52.796 | -7.737 |
| TOP4 | 85.355 | 88.440 | 84.282 | 86.444 | 55.685 | -3.922 |
| RANDOM2 moyenne 16 | 74.168 | 76.544 | 74.230 | 75.324 | 57.362 | — |
| RANDOM3 moyenne 16 | 82.859 | 85.224 | 82.495 | 83.920 | 53.831 | — |
| RANDOM4 moyenne 16 | 86.215 | 87.881 | 86.287 | 87.136 | 55.218 | — |

La sélection COVER3 (LAST, WORD, MARKOV) maximisée sur OOF atteint sur 2020/21 **92,900 % de couverture oracle**, contre **80,037 %** pour les trois experts sélectionnés par performance individuelle et 83,920 % en moyenne pour les triplets aléatoires. L'avantage existe en 2020 et 2021 séparément. COVER4 monte à 93,654 %, la bibliothèque de 13 signatures à 95,281 % ; le plafond du précédent lot de six experts était 94,904 % sur les mêmes dates. La couverture apprend une certaine complémentarité des erreurs, et non le choix du modèle gagnant à l'avance. En particulier, le vote COVER3 ne fait que 50,850 %, LAST 57,362 %. Vote COVER2 identique à LAST par règle d'égalité ; le vote n'est pas le routeur recherché.

Ce résultat rend possible une bibliothèque compacte de candidats plutôt qu'un grand catalogue de variantes répétées. Il ne valide aucun sélecteur. Les sélections aléatoires sont 16 tirages de sous-ensembles par taille, distincts à l'intérieur de chaque sous-ensemble ; des sous-ensembles peuvent être répétés entre tirages. Les métriques des 48 tirages sont conservées dans metrics.json, sans sélectionner le meilleur sur TEST. Les 108 ajustements sont des rejeux de 18 experts et non 108 nouvelles grammaires. Les 56 évaluations de bibliothèques (LAST, FULL, 6 sélections déterministes, 48 aléatoires) sont des diagnostics associés, pas une campagne indépendante. Aucune promotion, réserve fermée, TWIN non apparié. Reproduction : Node.js, `node runner.js <CSV borné>`.
