# H+1 · Décomposition clôture/ancre/résidu

[Protocole avant calcul](PROTOCOL.md). 8757 TRAIN 2018, 2922 DEV 2019, six bras. 16 fichiers natifs vérifiés ; aucune réserve 2022–26. Fixtures PASS, deux exécutions identiques.

| Bras | BA cible clôture | Accuracy | BA cible ancre (diagnostic) | Δ LAST pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 56.048 % | 56.023 % | 32.384 % | 0.000 | 0.000 | 0 / 0 |
| ANCHOR | 55.593 % | 55.578 % | 47.131 % | -0.455 | -2.088 | 472 / 485 |
| RESID | 53.252 % | 53.251 % | 32.407 % | -2.796 | -4.431 | 348 / 429 |
| CROSS | 56.048 % | 56.023 % | 32.384 % | 0.000 | 0.000 | 0 / 0 |
| DOM | 56.048 % | 56.023 % | 32.384 % | 0.000 | 0.000 | 0 / 0 |
| LAG | 56.546 % | 56.331 % | 36.555 % | 0.498 | -0.350 | 135 / 126 |

**Conclusion** : CROSS et DOM ne changent aucune décision contre LAST. LAG donne +0,498 pp mais borne −0,350 pp, donc non confirmé. ANCHOR 55,593 %, RESID 53,252 % sont inférieurs à LAST. Diagnostic instructif : la cible ancre coïncide avec la cible clôture sur 67,248 % des origines, mais les décisions LAST ont 32,384 % de BA contre cette autre cible. Ce n'est pas une nouvelle prévision validée : modèle entraîné pour la clôture, cible ancre calculée seulement après la clôture suivante pour ce diagnostic. Cela montre qu'un bon score de clôture ne se lit pas comme une bonne prévision de l'évolution du centre de la bougie. Cela ne prouve ni un effet bid/ask ni un mécanisme causal. Les origines dominées par résidu sont 1524 (798 non-hausses, 726 hausses), autres 1398 (694/704). Pas de retune, aucune promotion, aucun CUT apparié.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `d21c9ed88ab2a085ce9f7680e0209d22befd216626167f68f30c82ad909cefe9`. Aucun prix brut, poids ou résultat individuel publié.
