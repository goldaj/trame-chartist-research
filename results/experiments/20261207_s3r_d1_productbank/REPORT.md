# D1-154 PRODUCTBANK

**53,83 %** pour les 119 champs avec produits explicites, sous les **54,52 %** de TWIN (14 champs) et les **54,17 %** des trois interactions compactes (17 champs), au-dessus du témoin de largeur par duplication (**52,79 %**). Δ vs TWIN −0,686 point, IC95 % apparié mensuel [−2,905 ; +1,642] points, deux années gagnantes sur cinq. Brier 0,247462 contre 0,247736 (écart descriptif −0,11 %). L'amélioration brute au Brier n'est pas une amélioration directionnelle.

Les 105 produits donnent un rang centré TRAIN de 111 à 111 champs au total ; 510 directions changent (27,86 % de masse équilibrée), assez nombreuses sur le papier mais non corrigées par ce modèle. Dupliquer 105 colonnes sans information supplémentaire change déjà 244 décisions parce que cela modifie la pondération implicite du Ridge. Les bras ont même adaptation et même décision au seuil ; aucun réseau plus grand n'a été testé ici.

Sur 1 826 clôtures 2017–21, TWIN est reproduit exactement. Deux exécutions, métriques et archive privée identiques ; fixtures produits signés, largeur égale, causalité de TWIN. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_154_PRODUCTBANK.md) · [Code](/research/s3r_d1/productbank_d1_154.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.productbank_d1_154 --out daily154
```
