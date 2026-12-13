# Témoin d’ordre sous Ridge : contrôler deux matrices, pas une

Après centrage et normalisation TRAIN, appeler X les lignes d'entraînement et S les lignes de score. À alpha fixé, sans pénaliser l’interception, le chemin du modèle vers le score dépend de **K_TT = XXᵀ** et de **K_ST = SXᵀ** : la prédiction non tronquée est la moyenne des cibles plus K_ST (K_TT + nαI)⁻¹ appliquée aux cibles centrées. L’égalité des deux matrices est **suffisante** pour reproduire toutes les prédictions ; un changement n'est pas à lui seul une preuve d'intérêt pour la cible. Pour une équivalence plus générale, comparer l'opérateur complet sur les cibles centrées, pas seulement la norme des colonnes.

| Mutation sur 64 mots TRAIN et 8 mots score | Δ max K_TT | Δ max K_ST | Δ max de probabilité |
|---|---:|---:|---:|
| Même rotation partout | 0 | 0 | 0 |
| Rotation différente au score | 0 | 3,00 | 0,7143 |
| Histogramme sans positions | 4,50 | 4,50 | 0,5462 |
| Copies brutes de colonnes | 1,50 | 1,50 | 0,0236 |
| Copies compensées | <5×10⁻¹⁶ | <5×10⁻¹⁶ | <1,4×10⁻¹⁶ |

Le contre-exemple « rotation différente au score » ne change rien en TRAIN et retourne cinq décisions robustes sur la cible dernier symbole. Il illustre aussi pourquoi il **ne faut pas** injecter un changement de convention au score pour prétendre tester l’utilité de l’ordre : on testerait en partie un mauvais encodage entre les deux étapes. L'histogramme est ici un témoin qui enlève vraiment les positions ; le prédicat de présence d'une lettre n’a toutefois aucun changement de décision, car il ne nécessite pas l'ordre des lettres. Quelques bascules strictes de la cible alternante tombent à moins de 10⁻¹² du seuil : les présenter à part des bascules numériques robustes.

Avant un nouvel essai TRAME : partir du même support causal, vérifier qu'un témoin de destruction enlève la propriété revendiquée sur une fixture, vérifier K_TT et K_ST et signaler les bascules à la précision du seuil. Sur de grandes cohortes, vérifier algébriquement une permutation/duplication exacte, ou utiliser un contrôle par blocs pour éviter de matérialiser une matrice quadratique ; un contrôle par échantillon ne certifie pas l'identité globale. Ce certificat vaut pour le Ridge indiqué, pas automatiquement pour des arbres ou des réseaux. Aucun score marché.

[Protocole avant calcul](./PROTOCOL.md), [script](./check.py), [résultats](./metrics.json). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py`.
