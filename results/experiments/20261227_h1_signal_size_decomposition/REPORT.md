# H+1 · Décomposition par amplitude : résultats

[Protocole avant calcul](PROTOCOL.md). 8735 TRAIN 2018, 2878 DEV 2019, six bras. 16 fichiers natifs vérifiés ; aucune réserve 2022–26. Fixtures PASS, deux exécutions identiques.

| Bras | BA | Accuracy | Δ LAST pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|
| LAST | 55.977 % | 55.942 % | 0.000 | 0.000 | 0 / 0 |
| SIZE | 55.977 % | 55.942 % | 0.000 | 0.000 | 0 / 0 |
| VOL | 55.977 % | 55.942 % | 0.000 | 0.000 | 0 / 0 |
| BOTH | 56.078 % | 56.046 % | 0.102 | -0.107 | 9 / 6 |
| REL | 55.977 % | 55.942 % | 0.000 | 0.000 | 0 / 0 |
| LAG | 55.977 % | 55.942 % | 0.000 | 0.000 | 0 / 0 |

**Diagnostic après réalisation, non causal** : décomposer les décisions LAST suivant la vraie amplitude du rendement suivant (inconnue à l'origine). Aucun cas exclu.

| Amplitude future (bp) | n | BA sous-groupe | Contribution à l'excès de BA vs 50 % (pp) |
|---|---:|---:|---:|
| 0 | 3 | non définie | -0.017 |
| ]0,1] | 71 | 42.329 % | -0.190 |
| ]1,10] | 576 | 54.720 % | 0.950 |
| ]10,50] | 1602 | 58.521 % | 4.740 |
| >50 | 626 | 52.257 % | 0.494 |

**Conclusion** : LAST 55,977 %. Sur ce lot, 4,740 des 5,977 points d'excès de BA (79,3 %) viennent des mouvements futurs de 10–50 bp (1602/2878 heures). Les mouvements ≤1bp retirent environ 0,207 pp au score ; le signal n'est pas principalement porté par les quasi-égalités. >50bp, excès 0,494 pp seulement. Il est donc faux de transformer cette analyse en règle de filtrage : amplitude future inconnue. Les informations causales d'amplitude à t, de volatilité et leur décalage n'altèrent aucune décision LAST à elles seules ; BOTH +0,102 pp, borne −0,107 pp, non confirmé. Diagnostic d'amplitude courante dans les agrégats : BA 52,49/52,53/57,05/56,81 % par classe, mais aucun changement de décision utile établi. N'en déduire aucun rendement ou mécanisme microstructurel. Aucun CUT apparié, aucune promotion, pas de retune.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `1e12706ba3b9b02b6ea69458797ad0e3fae1ba3f65710d041e1d32936014de91`. Aucun prix brut, poids ou résultat individuel publié.
