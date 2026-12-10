# VALID · Plus de capacité n'améliore pas AFFINEBREAKH
La grammaire et ses 3 974 émissions sur les 43 800 origines sont identiques au test H1-938. Le Ridge original redonne les prévisions sauvegardées exactement, pour les deux périodes d'entraînement. Le nouveau décodeur teste des projections non linéaires de 16 ou 64 coordonnées, avec trois graines appariées, avant le même ajustement Ridge.

| Décodeur | TRAIN court | TRAIN long |
|---|---:|---:|
| Ridge d’origine sur les tokens | 55,737 % | 55,726 % |
| Fourier 16 → Ridge | 55,727 % | 55,708 % |
| Fourier 64 → Ridge | 55,743 % | 55,720 % |

CUT reste à 55,714 %. La configuration principale (64, long) donne **−0,006 point** vs Ridge d'origine, IC apparié mensuel 95 % **[−0,043 ; +0,033]**. Brier pratiquement identique (0,245636 vs 0,245635). Le meilleur chiffre descriptif (64, court) n'est pas le bras principal et ne justifie pas une sélection. On ne voit pas ici d’effet robuste de la capacité ni de l'allongement de TRAIN. Conclusion limitée à cette grammaire et à ces décodeurs, ni test indépendant ni règle générale sur les grands modèles.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_affine_fourier.py) · [Agrégats](metrics.json). Deux exécutions identiques, réserve fermée, aucun prix ou fichier par cas publié. Rejouer depuis le dépôt préparé avec l'archive privée H1-938 en argument, un fil CPU.
