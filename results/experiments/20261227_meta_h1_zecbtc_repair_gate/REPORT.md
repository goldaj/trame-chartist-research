# Détectabilité des réparations ZECBTC H+1

**Verdict : le routeur OOF ne trouve aucun état de correction autorisé.** Les deux experts du lot précédent sont reproduits strictement sur DEV : LAST 56,480 %, DETAIL 57,069 %, oracle de correction non causal 63,071 %. Ce test porte exclusivement sur la capacité de sélectionner ces réparations à l'origine. 
654 heures d'août pour ajuster les experts, 720 heures septembre OOF pour apprendre les gates ; réajustement août/sept sur 1374 heures, DEV 1337 heures novembre/décembre. Archives vérifiées, mêmes origines et mêmes règles. Pas de nouvelle source ou retune.

En septembre OOF, LAST 55,057 %, DETAIL 52,024 %, 183 désaccords, delta −3,032 pp, borne descriptive −5,846 pp. La comparaison de confiance ne produit aucune occurrence où DETAIL est plus confiant sur un désaccord. Les deux états soutenus (98 et 85 désaccords) ont bornes négatives, les deux autres aucun support. GLOBAL et les quatre LOCAL rejettent conformément au protocole.

| Bras DEV | BA | Delta LAST (pp) | Borne inf. (pp) | Changements | Réparations / dégradations |
|---|---:|---:|---:|---:|---:|
| LAST | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| DETAIL | 57.069 % | 0.589 | -0.973 | 168 | 88 / 80 |
| CONF | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| GLOBAL | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| LOCAL | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| PLACEBO | 56.480 % | 0.000 | 0.000 | 0 | 0 / 0 |
| ORACLE | 63.071 % | 6.591 | 5.536 | 88 | 88 / 0 |

**Conclusion.** CONF, GLOBAL, LOCAL et PLACEBO ne changent aucune décision LAST. L'écart entre potentiel rétrospectif et détection réelle persiste : les états observés dans la validation ne justifient pas de modifier des décisions ; oracle 88 réparations, aucune dégradation parce qu'il connaît la réponse, non prédictif. Le test permet de ne pas inventer une route de sélection sur DEV déjà connu. Les données de septembre sont courtes, les états sont rares et les probabilités des experts non calibrées ; ce n'est pas une preuve d'impossibilité générale. Ne pas modifier le seuil de confiance ou les états sur ces dates. Chercher support plus long ou information nouvelle indépendante de la confiance, sans ouvrir de réserve.

Protocole avant calcul `1b1b3859fe08d9520dfe3a75550e6e3540c31cc7`. Deux exécutions identiques, 0,72 s cumulées Python/NumPy, fixtures et reproduction des deux scores source PASS. Sept bras/replays dont un oracle non causal, 4 états OOF. Reproduction : python runner.py BTC_H1_2019 ZECBTC_H1_ARCHIVES. CUT 55,308 % historique non apparié, aucun 60% confirmé, pas de promotion ou conseil financier.
