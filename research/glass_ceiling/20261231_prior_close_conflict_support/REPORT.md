# J+1 · Conflit ordinal : support absent, rotation non appariée au mécanisme

[Pré-enregistrement](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), commit préalable `3ed92a2bbaa2a19cc4ca90db39e76993c67abf93`. 45 triplets géométriques (8 strictement conflictuels), 116 contrôles de causalité par préfixe, deux exécutions identiques en 0.25s cumulées, FNV64 `952ebfe3a9558bac`. Aucun label ni nouveau fit utilisé.

La condition de conflit est mathématiquement équivalente à P<C<O ou O<C<P dans les classes ordinales, donc |P−O|≥2 est nécessaire. Le code de conflit est toujours nul dans les 6 TRAIN/CAL/DEV réels de ce corpus ; seul un jour unique TRAIN le plus long présente un écart ordinal ≥2, sans conflit. Dans les 2 557 origines DEV non chevauchantes entre fenêtres, 20 456 termes de mots (les jours se répètent), **19 561/20 456 (95,63 %) P=O**, 0 écart ≥2, 0 conflit. La rotation de P crée 1 949 conflits et 1 110/2 557 origines de somme non nulle. Ce n'est pas un témoin conservant le support du mécanisme, bien qu'il préserve les marges dans chaque fenêtre.

| DEV | Origines | P=O (termes/8N) | ≥2 réel | Conflits réel/rot | Origines net non nul réel/rot |
|---|---:|---:|---:|---:|---:|
| 2015 | 365 | 2847/2920 | 0 | 0/285 | 0/163 |
| 2016 | 366 | 2696/2928 | 0 | 0/288 | 0/154 |
| 2017 | 365 | 2808/2920 | 0 | 0/201 | 0/143 |
| 2018 | 365 | 2809/2920 | 0 | 0/344 | 0/172 |
| 2019 | 365 | 2766/2920 | 0 | 0/301 | 0/172 |
| 2020–21 | 731 | 5635/5848 | 0 | 0/530 | 0/306 |

En 2020–21, les 738 jours uniques effectivement utilisés dans ces mots contiennent 711 égalités ordinales et 0 écart ≥2. Les 731 origines récentes ont 0 conflit réel contre 530 termes rotatifs, 306/731 sommes nettes non nulles. Il ne faut pas compter 5 848 termes comme observations indépendantes. Cette qualification explique **exactement** l'alias LAST sur les six fenêtres, et retire au résultat 56,242 % de la rotation 2019 tout statut de comparaison de même mécanisme. Aucun signal n'a été démontré, ni rejet universel hors échantillon. Filtre avant backtest futur : vérifier la jointure physique/arithmétique, les cellules accessibles et le nombre d'événements distincts, puis construire un placebo conditionnel conservant le support légal plutôt qu'une rotation qui invente des conflits. Ici le placebo conservant l'absence de conflit serait lui aussi LAST ; abandonner cette famille sur la donnée actuelle.

Aucune simulation supplémentaire ni accès réserve. Rejeu `node run.js FICHIER_D1_BORNE_2012_2021.csv` (3654 lignes épinglées).
