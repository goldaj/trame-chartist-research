# Token de classement relatif des actifs : cohérence transitive et direction BTC

Protocole préalable [9305ae8](https://github.com/goldaj/trame-chartist-research/commit/9305ae8d4ef3b0a38b57261d9e930535698efbd5). 727 TRAIN/731 TEST jours communs, 16 archives Bitstamp natives et ratios de clôtures exacts (Fraction depuis chaînes JSON), 75 ordres faibles réalisables sur729 vecteurs de six comparaisons ternaires. Énumération exhaustive, aucun état observé illégal. Les 24 permutations strictes sont toutes observées TRAIN et TEST ; zéro égalité exacte en TEST. 10 ajustements, deux rejeux identiques. 

| Bras joint | Top1 % | NLL nats | Masse impossible % | Top1 impossible | Borne gain NLL vs PRODUCT-RANK |
|---|---:|---:|---:|---:|---:|
| PRODUCT-ROOT | 9.166 | 4.13620 | 61.914 | 0 | 0.01526 |
| MASK-ROOT | 9.166 | 3.17089 | 0.000 | 0 | 0.98057 |
| JOINT-ROOT | 3.830 | 3.24425 | 0.000 | 0 | 0.89435 |
| PRODUCT-RANK | 5.335 | 4.15977 | 62.008 | 182 | 0.00000 |
| MASK-RANK | 7.798 | 3.19189 | 0.000 | 0 | 0.96713 |
| JOINT-RANK | 3.967 | 3.39003 | 0.000 | 0 | 0.74214 |

| Bras BTC | BA % | Changements | Réparations / dommages | Borne basse Δ LAST pp |
|---|---:|---:|---:|---:|
| LAST | 57.362 | 0 | 0/0 | 0.000 |
| RANK | 54.175 | 342 | 163/179 | -7.833 |
| LAST-RANK | 57.950 | 172 | 90/82 | -2.882 |
| LAST-LAG-RANK | 54.580 | 260 | 116/144 | -6.828 |

**Le masque structurel est important pour la cohérence :** PRODUCT-RANK produit 182 top1 incohérents sur731 et alloue62,008 % de masse à des ordres impossibles, tandis que MASK-RANK élimine tous les cas incohérents et améliore la NLL de0,968 nats (borne+0,967). MASK-ROOT statique NLL3,17089, supérieure au sens de perte plus basse que JOINT-ROOT3,24425 (gain0,07336, borne+0,05182). Ce n'est pas principalement une capacité d'anticipation : MASK-ROOT statique est meilleur que les variantes conditionnées au rang courant. Les égalités sont possibles en théorie même si non observées, ne pas les déclarer impossibles ni modifier le support sur TEST. 

Pour direction absolue BTC, LAST-RANK 57,950 % vs LAST57,362 %, +0,588 point, 90 réparations et82 dommages ; borne−2,882 points. RANG seul54,175, rang retardé54,580. L'anticipation d'un ordre relatif n'est pas l'anticipation d'une hausse ; aucune amélioration directionnelle confirmée. TWIN non apparié, réserve fermée, aucune promotion. 

Reproduction `python runner.py <6 dossiers historiques Bitstamp>`. Aucun prix, poids, prévision individuelle ni source Binance publiés.
