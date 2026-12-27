# Token monde H+1 : dépendance jointe et apprentissage après vérité

[Protocole](PROTOCOL.md) épinglé `7ceba15d1491b93021662deca8713c038e32b9fc`. 1452 TRAIN,1448 TEST, trois actifs BTC/LTC/ETH, 8 états possibles au prochain instant, 7 bras, deux sorties identiques (SHA-256 `bbfa72747a979574c9a4719eba684ddba7d5a20bd981df49bb52e24aabfdb5f7`). Archives pre-2022 officielles SHA-256, même support que lot discordance. Projection converge ≤21 cycles, erreur marginale max9,988e−11, rapport de cotes/idempotence/produit indépendant contrôlés. Aucun prix individuel. 

| Bras | Top-1 monde % | NLL jointe | Somme NLL marges | Terme dépendance | BTC BA % | LTC BA % | ETH BA % |
|---|---:|---:|---:|---:|---:|---:|---:|
| ROOT | 33,771 | 1.72561 | 2.07937 | -0.35376 | 50,000 | 50,000 | 50,000 |
| OWN | 28,867 | 2.06333 | 2.06333 | -0.00000 | 57,261 | 53,545 | 55,261 |
| JOINT-WORLD | 36,326 | 1.73238 | 2.06987 | -0.33749 | 54,196 | 52,845 | 54,779 |
| IPF-OWN | 35,290 | 1.71098 | 2.06333 | -0.35235 | 57,261 | 53,545 | 55,261 |
| IPF-WORLD | 36,326 | 1.72250 | 2.07061 | -0.34811 | 54,196 | 52,845 | 54,779 |
| ONLINE-ROOT | 33,771 | 1.72398 | 2.07957 | -0.35559 | 48,497 | 49,928 | 49,790 |
| ONLINE-IPF-OWN | 35,290 | 1.70874 | 2.06333 | -0.35459 | 57,261 | 53,545 | 55,261 |

**Le token monde s'améliore, pas la direction marginale.** IPF-OWN top1 35,290 % contre28,867 % pour produit OWN (+6,423 pp), NLL baisse de0,35235 nat (borne+0,31630). La NLL marginale est identique à précision numérique ; les 4344 décisions directionnelles (1448×3) sont exactement les mêmes qu'OWN. La dépendance seule explique donc cette amélioration de distribution. IPF-WORLD a top1 plus élevé (36,326 %) mais réductions directionnelles contre OWN, exactement les mêmes décisions que JOINT-WORLD. 

**Retour de vérité en ligne.** ONLINE-IPF-OWN baisse encore la NLL1,71098→1,70874 (gain0,002244 nat, borne+0,000234), amélioration dans chacun des deux mois, top1 inchangé, 4344 décisions marginales inchangées. ONLINE-ROOT seul gain0,001633 nat contre ROOT avec borne−0,000388 ; BTC BA48,497 %. Ceci confirme à H+1 l'utilité de l'apprentissage après observation réelle pour la distribution du token et non pour sa direction sur ce lot. Produit OWN et IPF ont le même score BTC57,261 %, pas comparaison appariée à CUT. Le terme dépendance est simplement NLL jointe moins somme marginale ; ne pas assimiler à estimation d'information mutuelle. Bootstrap par mois sur origines admissibles, latence réelle non attestée. 

[Code](runner.py) · [Métriques](METRICS.json). Pas de promotion, réserve fermée, recherche individuelle non commerciale.