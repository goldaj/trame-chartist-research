# Factorisation du token conjoint H+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/d238c189c35eee281aa6ca47c751bfeb2b52189b/results/experiments/20261228_h1_factorized_joint_context/PROTOCOL.md). 14 évaluations, 25 152 vérifications de normalisation et ordre de produit, arbre de 10 arêtes. Les quatre scores BA/brut de LOOKUP sont identiques au [lot de capacité](../20261228_h1_joint_context_capacity_gate/REPORT.md). 8 726 TRAIN, 1 430+1 430 DEV. Aucun changement de données ou de seuils.

| Bras | Août–sept BA % | Nov.–déc. BA % | NLL équilibrée août–sept | NLL nov.–déc |
|---|---:|---:|---:|---:|
| LAST | 55,122 | 56,861 | 0.688153 | 0.683772 |
| NB-SIGN | 55,192 | 56,615 | 0.689365 | 0.685273 |
| NB-CANDLE | 54,925 | 58,346 | 0.688751 | 0.679260 |
| NB-ALL | 54,894 | 57,826 | 0.689801 | 0.680336 |
| CHAIN-ALL | 53,572 | 56,932 | 0.690124 | 0.681962 |
| TREE-ALL | 55,001 | 57,254 | 0.687760 | 0.682598 |
| LOOKUP | 51,352 | 53,357 | — | — |

**NB-CANDLE** (les quatre bits de la bougie, sans sept signes supplémentaires) obtient 58,346 % en nov.–déc. contre 56,861 % LAST, +1,485 pp et borne descriptive +0,226 pp, 74 réparations −54 dégradations = +20 nettes, NLL 0,679260 contre0,683772. Mais en août–sept. 54,925 % contre55,122 %, −7 nettes, borne−1,417 pp. Pas de transport sur les deux fenêtres. NB-ALL 54,894/57,826 % (bornes−2,000/−0,333), TREE-ALL55,001/57,254 % (bornes−1,897/−0,885) ; TREE améliore modestement NLL dans les deux fenêtres sans gain de direction confirmé. La factorisation récupère une grande partie de la perte causée par LOOKUP, mais ne justifie pas une nouvelle règle promue. Le choix du meilleur bras après test est exploratoire.

## Méthode

On factorise P(LAST et bits | classe) en tables Bernoulli conditionnées à LAST et classe, et éventuellement un parent. Un arbre commun aux quatre strates (classe×LAST) maximise la moyenne des informations mutuelles conditionnelles, avec lissage fixe de Jeffreys, racine première colonne. On ne choisit pas séparément un arbre par cible test ni n'utilise ses sorties futures. Contrôle synthétique copie parfaite de bit : NB double presque log-odds absolues (2,7357), contre1,3857 pour chaîne (lissage non nul), ce qui montre la redondance que le produit indépendant peut amplifier. La normalisation exacte sur 2^11 mots des modèles à 11 facteurs et sur alphabets actifs des autres modèles est vérifiée à 1e−10. Aucune valeur de poids ou table individuelle publiée.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4> <2019-four-months>`, Python/NumPy un thread CPU. 16 SHA256 vérifiés, pas d'archive nouvelle, pas d'accès à la réserve. Scores exploratoires sur fenêtres réutilisées, CUT gelé non apparié, aucun 60 % confirmé.
