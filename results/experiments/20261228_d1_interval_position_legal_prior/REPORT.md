# Sensibilité au support légal du mot de position J+1
Protocole ca368d9046ae752e7b960e93acd5d09b463a8ed2, 8748 configurations mot×dernier signe, support légal COUNT88/162, JOINT130/486, 42 ajustements/replays (six fenêtres chronologiques déjà connues). Tous les états historiques dans l'ensemble légal. NOM reproduit exactement BA et NLL agrégées du lot préalable pour LAST, COUNT et JOINT (18/18 comparaisons de chaque métrique).
 
| DEV | COUNT BA | JOINT BA | COUNT NLL nominal→légal | JOINT NLL nominal→légal | Directions changées, tous bras |
|---|---:|---:|---:|---:|---:|
| 2015 | 45.954 % | 45.372 % | 0.801370 → 0.791277 | 0.870771 → 0.830993 | 0 |
| 2016 | 45.623 % | 46.749 % | 0.760236 → 0.755614 | 0.844509 → 0.811593 | 0 |
| 2017 | 51.208 % | 51.638 % | 0.728912 → 0.724176 | 0.759942 → 0.742373 | 0 |
| 2018 | 52.437 % | 52.996 % | 0.706785 → 0.705090 | 0.728192 → 0.717676 | 0 |
| 2019 | 51.357 % | 51.889 % | 0.697886 → 0.697809 | 0.724987 → 0.717541 | 0 |
| 2020 | 53.516 % | 53.718 % | 0.721195 → 0.718609 | 0.738143 → 0.729279 | 0 |

**Conclusion.** Zéro changement de décision par retrait de la masse impossible, à masse totale constante ou masse par cellule constante, tous lots. La version LEGAL améliore néanmoins la NLL équilibrée pour COUNT et JOINT sur 6/6 fenêtres, avec déplacement maximal des probabilités JOINT 2,515 points en 2018. En 2020/21 JOINT passe de 0,738143 à 0,729279 nats mais LAST fait 0,690980. La correction est distributionnelle, pas directionnelle. EQUAL-CELL donne de très faibles différences compatibles avec normalisation des classes, sans changement de décision. Le diagnostic H+1 se transporte ici ; ni la masse impossible ni sa correction ne suffisent à franchir le plafond. Aucun résultat de marché indépendant nouveau, pas de promotion/retuning. 

Reproduction `node run.js <préfixe CSV lignes 1–3654>`; SHA et FNV épinglés, aucune nouvelle acquisition. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
