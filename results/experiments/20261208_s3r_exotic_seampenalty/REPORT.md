# H1-499 SEAMPENALTY — huit champs, six informations

Dans SEAMWORD, les deux caractéristiques intérieures se déduisent exactement du total et de l'extérieur. Les huit colonnes viennent donc d'une carte A de rang six. Pour une prédiction Xβ, l'écriture longue réalise β=Aw ; parmi les w qui la réalisent, la norme minimale au carré vaut βᵀ(AAᵀ)⁻¹β. En compact, il suffit donc de reprendre cette pénalité non isotrope (la matrice n'est pas diagonale dans les coordonnées originales). Deux de ses directions ont un poids de 1/3, les quatre autres de 1, avant le facteur Ridge 0,1. Sur ces champs bornés, la normalisation usuelle ne change pas cette équivalence.

| Décodeur | Score équilibré | Différence de décision vs version longue |
|---|---:|---:|
| Long, pénalité isotrope | 55,6128 % | 0 |
| Compact, pénalité induite | 55,6128 % | 0 |
| Compact, pénalité isotrope | 55,6085 % | 6 |
| CUT | 55,7143 % | 469 |

Le compact avec pénalité induite reproduit les probabilités longues à **1,11 × 10⁻¹⁶** près. L'écart maximal sans correction de pénalité est 0,001492. Les six décisions qui changent par simple reparamétrage ne prouvent aucun apport d'information (+0,004 point pour le long ; IC [−0,007 ; +0,016]). C'est un contrôle technique à réutiliser pour les tokens riches, pas un nouveau résultat de marché.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/seampenalty_h1.py). Reproduction exacte de l’archive H1-498 avant comparaison ; fixtures de redondance, rotation orthonormée sans redimensionnement et mutation des labels hors TRAIN. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/seampenalty_h1.py exotic499/a
```
