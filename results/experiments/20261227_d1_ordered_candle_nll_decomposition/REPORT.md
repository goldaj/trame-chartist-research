# Décomposition de l'amélioration de NLL — bougie J+1

Préenregistrement [`f1f6e1492e0e2f8c5c4ba79e6b2c2ddd3ec00c77`](https://github.com/goldaj/trame-chartist-research/commit/f1f6e1492e0e2f8c5c4ba79e6b2c2ddd3ec00c77). 42 replays de modèles/témoins déjà réalisés, métriques originelles identiques exactement (hors nouveaux champs), deux exécutions identiques, identité de chaîne vérifiée à chaque origine. Ce n'est pas une nouvelle simulation indépendante. Réserve fermée.

Gains positifs = réduction de NLL en nats vs produit de même conditionnement.

| TEST | Bras | Gain joint | Gain de direction | Borne direction | Gain de forme conditionnelle | Borne forme | Part forme % |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | MASK-ROOT | 0.05924 | 0.00013 | -0.00013 | 0.05911 | 0.05887 | 99.78 |
| 2015 | JOINT-ROOT | 0.03206 | 0.00007 | -0.00007 | 0.03199 | 0.00699 | 99.79 |
| 2015 | MASK-CURRENT | 0.05635 | 0.00149 | -0.00021 | 0.05486 | 0.04737 | 97.36 |
| 2015 | JOINT-CURRENT | 0.02628 | 0.00152 | -0.00013 | 0.02476 | -0.00161 | 94.22 |
| 2016 | MASK-ROOT | 0.04954 | -0.00023 | -0.00049 | 0.04976 | 0.04951 | 100.46 |
| 2016 | JOINT-ROOT | 0.03299 | -0.00010 | -0.00022 | 0.03309 | 0.02297 | 100.31 |
| 2016 | MASK-CURRENT | 0.04340 | 0.00022 | -0.00084 | 0.04318 | 0.04076 | 99.49 |
| 2016 | JOINT-CURRENT | 0.02475 | -0.00117 | -0.00225 | 0.02593 | 0.01466 | 104.75 |
| 2017 | MASK-ROOT | 0.04374 | -0.00047 | -0.00092 | 0.04422 | 0.04373 | 101.09 |
| 2017 | JOINT-ROOT | 0.02188 | -0.00011 | -0.00021 | 0.02198 | 0.01235 | 100.49 |
| 2017 | MASK-CURRENT | 0.03995 | -0.00123 | -0.00232 | 0.04117 | 0.03760 | 103.07 |
| 2017 | JOINT-CURRENT | 0.01984 | -0.00100 | -0.00219 | 0.02085 | 0.00961 | 105.06 |
| 2018 | MASK-ROOT | 0.03855 | 0.00037 | 0.00019 | 0.03818 | 0.03801 | 99.04 |
| 2018 | JOINT-ROOT | 0.02497 | 0.00010 | 0.00005 | 0.02487 | 0.01476 | 99.61 |
| 2018 | MASK-CURRENT | 0.03538 | 0.00141 | 0.00087 | 0.03396 | 0.03208 | 96.00 |
| 2018 | JOINT-CURRENT | 0.01988 | -0.00049 | -0.00175 | 0.02037 | 0.01000 | 102.48 |
| 2019 | MASK-ROOT | 0.03543 | 0.00015 | -0.00017 | 0.03528 | 0.03495 | 99.57 |
| 2019 | JOINT-ROOT | 0.02435 | 0.00004 | -0.00004 | 0.02431 | 0.01393 | 99.86 |
| 2019 | MASK-CURRENT | 0.03123 | 0.00017 | -0.00052 | 0.03106 | 0.02942 | 99.46 |
| 2019 | JOINT-CURRENT | 0.01986 | 0.00248 | 0.00053 | 0.01738 | 0.00784 | 87.51 |
| 2020–21 | MASK-ROOT | 0.03294 | -0.00005 | -0.00022 | 0.03299 | 0.03284 | 100.16 |
| 2020–21 | JOINT-ROOT | 0.00941 | -0.00001 | -0.00004 | 0.00942 | 0.00608 | 100.10 |
| 2020–21 | MASK-CURRENT | 0.02821 | 0.00037 | -0.00006 | 0.02783 | 0.02712 | 98.68 |
| 2020–21 | JOINT-CURRENT | 0.00553 | -0.00001 | -0.00024 | 0.00554 | 0.00192 | 100.11 |

**Conclusion de méthode :** 2020/21, le masque conditionnel améliore la NLL jointe de 0,028206 nats. 0,027835 (98,68 %) provient de la structure low/high/close **une fois le sens connu**. La composante direction est 0,000371 nats, borne −0,000056. Le joint conditionnel améliore la forme tout en perdant très légèrement sur le sens (part de forme >100 %). Ainsi un gain de token complet peut être massif en termes relatifs sans apporter une information supplémentaire sur la direction. Le même phénomène domine les autres fenêtres, y compris les petites améliorations directionnelles positives en 2018 ou 2019 qui ne se maintiennent pas sur 2020/21.

La décomposition vaut pour les distributions estimées, non pour l'information mutuelle vraie du marché. On ne peut pas déduire d'un gain de forme que la direction est impossible à prévoir. Toute future grammaire multi-composants devrait mesurer séparément direction/NLL conditionnelle/top1 joint/BA et conserver un témoin qui verrouille la marginale de direction. Aucun retuning. Source Bitstamp D1 bornée avant 2022 et attribution au protocole ; aucune donnée par cas publiée.
