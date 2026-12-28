# Deux retards négatifs et alias de mémoire observée
Protocole feed679f21063d27c5ad441ba3977dcea9118287. **439 754 compositions, 1378 triplets stationnaires admissibles**, dont 193 à covariances retard1 et retard2 strictement négatives. 14 mêmes optima BA, dont 9 décisions identiques sur le support ; 179 optima strictement améliorés par la paire. Comptes combinatoires, pas une distribution de marché.
 
| N | Stationnaires | Deux retards négatifs | BA identique | BA supérieure avec paire |
|---:|---:|---:|---:|---:|
| 4 | 12 | 2 | 0 | 2 |
| 6 | 32 | 5 | 1 | 4 |
| 8 | 69 | 12 | 0 | 12 |
| 10 | 130 | 15 | 0 | 15 |
| 12 | 224 | 35 | 5 | 30 |
| 14 | 360 | 45 | 2 | 43 |
| 16 | 551 | 79 | 6 | 73 |

**Justification.** Une table t_{abc} stationnaire a ses marges AB et BC égales. On peut en construire une chaîne stationnaire sur les paires par transition de (a,b) vers (b,c) proportionnelle à t_{abc}, avec poids de paire nul exclu. La contribution d'une cellule à BA est maximisée par la prévision 1 si n0×t_{ab1}>n1×t_{ab0}, sinon 0. En fusionnant les deux cellules partageant b, on ne peut augmenter la somme des maxima ; égalité si les maximisateurs sont compatibles (avec possibles égalités). Le calcul entier compare les sommes à dénominateur commun 2n0n1.
 
Témoin strict trouvé sur grille N=12, t=(1,1,1,2,1,2,2,2) dans ordre 000…111 : deux covariances strictement négatives ; LAST=[1,0], paire=[0,1,1,0], numérateurs BA36→41. La grille N≤16 ne produit pas de témoin d'alias sur huit cellules positives selon le critère annoncé.
 
**Construction complémentaire après la grille (hors décompte) :** t=(2,4,5,4,4,5,4,2) à N=30, n0=n1=15. Marges de paire AB=BC=(6,9,9,6), covariances retard1 et retard2 à facteur positif près −45 et −15. LAST=[1,0] et paire=[1,0,1,0] ; les huit cellules sont positives, et toutes les décisions sont identiques à LAST. Cela prouve que les deux associations négatives ne suffisent pas à imposer une amélioration de direction avec mémoire2, même sous stationnarité. La construction ne prouve pas que le marché suit ce modèle, ni que sa mémoire est d'ordre deux. Aucun marché, fit ni promotion. Reproduction grille `node run.js`.
