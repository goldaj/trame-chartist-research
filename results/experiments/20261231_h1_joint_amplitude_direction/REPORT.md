# H+1 · Décodeur conjoint contre produit des marginales

[Protocole](PROTOCOL.md) fixé à `a7d5afc5d809e589efe2d9209b990cc7a130a74a`; [code initial](check.py), [correction égalités numériques](check_fixed.py), [agrégats](metrics.json), [trace initiale](metrics_initial.json). 12 scores,16 SHA,364 préfixes; 12 troncatures et mutations de première étiquette,6 paires aux marginales rigoureusement appariées à 1e-12. Première exécution révélait une égalité flottante sur le seuil .5 : le produit et la normalisation pouvaient basculer une direction brute différente alors que les marginales coïncidaient. Correction explicite: tolérance commune +1e-12 aux deux seuils (égalités restent classe0), assertion des deux décisions; aucune modification de modèle/distribution/token conjoint, Brier, BA équilibrée. Deux relectures corrigées 1,292/1,093s identiques SHA256 `901694bb86892b701501364928b7690f35f1c7ed86a5432ebc2efc129163b2de`.

| Bras | Token exact août–sept % | Token exact nov–déc % | Log loss nov–déc | BA équilibrée du sens nov–déc % |
|---|---:|---:|---:|---:|
| FACT-FROZEN | 16.404 | 15.581 | 2.151023 | 49.114 |
| JOINT-FROZEN | 13.258 | 14.607 | 2.151362 | 49.114 |
| FACT-ONLINE | 14.906 | 15.730 | 2.147607 | 48.033 |
| JOINT-ONLINE | 14.682 | 14.682 | 2.148115 | 48.033 |
| FACT-ROLL720 | 15.655 | 14.382 | 2.148233 | 49.886 |
| JOINT-ROLL720 | 14.082 | 13.333 | 2.159993 | 49.886 |

Les 6/6 paires à marginales identiques voient le score conjoint se dégrader sous estimation JOINT, donc **augmenter le nombre de cellules n'améliore pas le prochain token exact**. Recent online FACT15,730→JOINT14,682%, 13R27D, borne −1,798pp, logloss2.147607→2.148115. Roulant FACT14,382→JOINT13,333, logloss2.148233→2.159993, borne de gain négative. Gel premier lot16,404→13,258%, 70R112D. Direction marginale équilibrée maximale 52,145/49,886 sur les deux lots, sous LAST54,954/57,019 ; employer LAST pour sens + amplitude marginale donne 16,030/16,854 dans les deux bras longs, supérieur au JOINT. Les scores du token exact et du sens sont deux objectifs; on ne déduit pas le sens de la direction du token MAP si le joint est utilisé. Aucun soutien à un modèle conjoint plus libre dans ce banc court. Réserve fermée.
