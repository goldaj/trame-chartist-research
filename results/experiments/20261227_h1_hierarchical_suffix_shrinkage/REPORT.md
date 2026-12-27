# H+1 · Suffixes hiérarchiques et préquentiels

[Protocole avant calcul](PROTOCOL.md). 8751 TRAIN 2018, 2910 DEV 2019, six bras. 16 fichiers natifs vérifiés ; aucune réserve 2022–26. Fixtures PASS, deux exécutions identiques.

| Bras | BA | Accuracy | Log-loss | Δ LAST pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 56.004 % | 55.979 % | 0.68587 | 0.000 | 0.000 | 0 / 0 |
| FIX8 | 54.339 % | 54.227 % | 0.69597 | -1.665 | -2.969 | 313 / 364 |
| MIX | 55.460 % | 55.430 % | 0.68604 | -0.544 | -1.034 | 29 / 45 |
| HIER | 53.619 % | 53.574 % | 0.69086 | -2.385 | -3.626 | 208 / 278 |
| ONLINE-LAST | 56.004 % | 55.979 % | 0.68592 | 0.000 | 0.000 | 0 / 0 |
| ONLINE-HIER | 54.382 % | 54.330 % | 0.68989 | -1.622 | -2.825 | 214 / 262 |

**Conclusion** : mélange uniforme 55,460 % se rapproche du témoin simple LAST 56,004 %, hiérarchie 53,619 %. L'ajout de chaque réponse vraie après notation remonte HIER à 54,382 % (+0,762 pp, borne descriptive −0,108 pp ; 107 réparations, 85 dégradations contre HIER figé), mais ne dépasse pas LAST. ONLINE-LAST ne change aucune décision et dégrade très légèrement log-loss ; l'apprentissage en ligne n'est pas suffisant pour améliorer ce signal. On ne conclut pas pour les autres familles. Aucun CUT apparié, aucun 60 %, aucun retune du MONITOR/DEV.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `18d94a64c07e8356a678f1badd636b2d763455f79a49e7959dd3f50b6ae76242`. Aucun prix brut, poids ou résultat individuel publié.
