# VALID · Retirer le signal déjà porté par TWIN ne sauve pas PALIRUN
À grammaire fixe, on compare les quatre combinaisons sur les mêmes **731 jours 2020–21**, avec 507 mots fermés et 698 émissions TRAIN. Les dates, seuils et prédictions de la référence TWIN ne bougent pas.

| Correcteur | Précision équilibrée |
|---|---:|
| Aucun (TWIN) | 56,317 % |
| Champs bruts / cible brute | 54,187 % |
| Champs bruts / erreur de TWIN à prédire | 54,438 % |
| Champs résidualisés / cible brute | 54,313 % |
| Champs résidualisés / erreur de TWIN à prédire (principal) | 54,313 % |

**−2,004 points** pour le bras principal contre TWIN (IC descriptif apparié mensuel **[−3,535 ; −0,287]**). Brier 0,246846 contre 0,246579. Résidualiser les champs et la cible donne le même résultat que résidualiser les champs seuls à l’arrondi : après la projection en TRAIN, les champs sont orthogonaux à l’ordonnée à l’origine et à TWIN, donc retirer la composante TWIN de la cible ne modifie pas les covariances utiles au Ridge. Avec les champs bruts, prédire l’erreur améliore légèrement le score du correcteur sans battre la référence.

Ce résultat porte sur un découpage et un segment exploratoire ; il ne valide pas un principe général sur tous les modèles. Il indique qu’il faut **isoler, dès le pilote, le signal supplémentaire d’une grammaire** avant d’augmenter sa capacité. Pas de nouvelle règle de segmentation ni de réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_pali_residual.py) · [Agrégats](metrics.json). Deux relectures CPU identiques ; `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_d1_pali_residual.py` depuis le dépôt préparé.
