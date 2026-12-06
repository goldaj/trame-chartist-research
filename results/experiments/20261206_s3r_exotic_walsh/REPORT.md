# Cycle 74 · WALSH : décomposer les alternances minute

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/52fca1431e9deca36bac347657235a68cb5664d8/research/s3r_exotic/PROTOCOL_74_WALSH.md). Un token contient les signes des variations minute projetés sur des motifs binaires à alternance lente ou rapide. Le témoin sans ordre garde uniquement les proportions de signes. Les témoins à seize champs décalent ou mélangent les mêmes signes.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + proportions de signes | 55,65 % |
| WALSH 4 composantes | 55,58 % |
| WALSH 16, primaire | 55,51 % |
| WALSH 63, reconstructible | 55,17 % |
| 16 composantes, signes décalés | 55,54 % |
| 16 composantes, signes permutés | 55,46 % |

Rendre la séquence de signes récupérable n’améliore pas la prédiction : ici 63 composantes font moins bien que quatre et moins bien que les proportions seules. La version primaire perd −0,205 point face à CUT (IC apparié 95 % −0,381 à −0,027). Le Brier monte de 0,245642 à 0,245733. Les 16 composantes ne dépassent pas les décalages de façon fiable; le critère préspecifié échoue. Cette conclusion vaut pour cet encodage, ce décodeur et les signes, pas pour l'ensemble des tokens riches.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture d’orthogonalité, reconstruction, distinction de l’ordre à signes égaux, invariance d’échelle et future et neutralité d’une lacune; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.walsh --out exotic74`

**Suite possible :** encoder directement les produits de signes par paires et triplets de minutes, selon des retards prédéfinis. Comparer les interactions directionnelles aux moyennes de signes et à une permutation qui préserve toutes les cases positives, négatives et nulles. Cela teste des relations non linéaires plutôt qu’une autre décomposition linéaire.
