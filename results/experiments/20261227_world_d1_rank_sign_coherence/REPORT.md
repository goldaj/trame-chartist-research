# Token mondial signe + rang : cohérence et verrou de signe

Protocole préalable [6dbf2a8](https://github.com/goldaj/trame-chartist-research/commit/6dbf2a8f97786280b3a0eef6d69f13c95f980216). 727 TRAIN/731 TEST jours, 16 SHA historiques Bitstamp, fractions exactes. **308 paires légales sur 1 200** : sur chaque ordre faible à k groupes, k+1 coupures de signe possibles, une seule pour chaque nombre de groupes en hausse. Fixture exhaustive 75×16, normalisation et marges signlock vérifiées. 8 bras, deux rejeux identiques.

| Bras | Top1 % | NLL | Masse impossible % | Borne gain NLL vs CONDITION-PRODUCT | BTC BA % | Borne Δ BTC pp |
|---|---:|---:|---:|---:|---:|---:|
| ROOT-PRODUCT | 0.958 | 5.23913 | 27.087 | 0.34233 | 50.000 | -10.600 |
| ROOT-MASK | 0.958 | 4.92323 | 0.000 | 0.65823 | 50.000 | -10.600 |
| ROOT-JOINT | 2.462 | 4.73527 | 0.000 | 0.79619 | 50.000 | -10.600 |
| ROOT-SIGNLOCK | 0.958 | 4.72047 | 0.000 | 0.82675 | 50.000 | -10.600 |
| CONDITION-PRODUCT | 3.694 | 5.62012 | 32.439 | 0.00000 | 57.515 | 0.000 |
| CONDITION-MASK | 3.694 | 5.21717 | 0.000 | 0.39417 | 57.528 | -2.026 |
| CONDITION-JOINT | 3.557 | 5.17177 | 0.000 | 0.37306 | 57.515 | 0.000 |
| CONDITION-SIGNLOCK | 3.146 | 5.06499 | 0.000 | 0.50558 | 57.515 | 0.000 |

Le produit conditionnel indépendamment du rang gaspille32,439 % de masse sur situations incompatibles, masque légal zéro ; gain NLL0,403, borne+0,394. SIGNLOCK garde la distribution complète des signes **exactement** mais renormalise les rangs par signe : NLL5,06499 contre5,62012 (gain0,555, borne+0,506) et 0 changement BTC, BA57,515 %. Le masque sans verrou modifie 68 directions, gain +0,012 point, borne−2,026 ; pas d'amélioration établie. La meilleure NLL est ROOT-SIGNLOCK statique (4,72047), mais son top1 n'est que0,958 %, et la direction BTC constante50 %. Enrichir le token peut rendre la prédiction du mot complet beaucoup plus difficile ; cohérence, log-loss et exactitude top1 ne sont pas interchangeables. 

Le verrou permet de conserver un bon prédicteur directionnel tout en ajoutant des éléments compatibles, mais ne lui apporte pas de nouveau signal. TWIN non apparié, réserve fermée, aucune promotion. `python runner.py <6 dossiers historiques>` ; prix, poids et prévisions unitaires non publiés.
