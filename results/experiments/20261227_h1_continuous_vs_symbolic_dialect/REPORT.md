# H+1 · Continu et symbolique à information égale

[Protocole avant calcul](PROTOCOL.md). 8728 TRAIN 2018, 2864 DEV 2019, six bras. 16 fichiers natifs vérifiés ; aucune exclusion volume/médiane supplémentaire après warmup et grille. Newton 3 itérations pour chaque modèle continu, contrôle perte descendante. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Brier | Δ LAST pp | Borne 5% pp | Δ COUNTS pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55.975 % | 0.24641 | 0.000 | 0.000 | 0.879 | -0.469 | 0 / 0 |
| COUNTS | 55.096 % | 0.24614 | -0.879 | -2.241 | 0.000 | 0.000 | 213 / 245 |
| BINLOG | 55.975 % | 0.24651 | 0.000 | 0.000 | 0.879 | -0.469 | 0 / 0 |
| REAL | 54.715 % | 0.24864 | -1.260 | -2.554 | -0.381 | -1.370 | 199 / 241 |
| REALSIGN | 56.081 % | 0.24645 | 0.106 | 0.034 | 0.985 | -0.338 | 3 / 0 |
| QUAD | 56.228 % | 0.24507 | 0.253 | -0.226 | 1.132 | -0.167 | 34 / 27 |

**Conclusion** : REALSIGN 56,081 % vs LAST 55,975 % (+0,106 pp ; borne descriptive +0,034 pp) ne change que trois décisions, toutes réparations. Signal minuscule sur DEV déjà exploré, pas robuste ni promu. QUAD 56,228 % (+0,253 pp, borne −0,226 pp), améliore légèrement Brier. BINLOG identique à LAST, REAL 54,715 %, COUNTS 55,096 %. Les informations continues peuvent être utiles à petite échelle mais le gain n'est pas établi au niveau requis ; discrétisation seule n'explique pas le plafond. Protocole à transporter sans retune sur une cible/période distincte. Aucun CUT apparié, aucune promotion.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont logloss et par bloc, SHA256 `925ef3bae966c69b4001196a057811d54f5cfe96845a9e2538f751894c520739`. Aucun prix brut, poids ou résultat individuel publié.
