# Contrôle H+1 de dérive par échange de blocs

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/f479fc00b047a4b176bc7f6bb3d1f53cb66d7e32/research/glass_ceiling/20261227_h1_drift_block_exchange/PROTOCOL.md), 16 empreintes validées, 3 fits reproduits TRAIN S1 2018, 24 replays diagnostiques (deux longueurs), 8 contrastes ×1000 permutations. 24 h : 92/60 blocs par paire, retraits 0/15 origines en fin ; 168 h : 13/8 blocs, 24/111 origines retirées. Aucun choix de règle. Fixtures PASS.

| Bloc h | Contraste | Périodes | Association pp | p95 abs pp | p empirique | Composition pp | p95 abs pp | Variation totale pp | p95 abs pp |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
| 24 | BAG vs LAST | 2018Q3→2019AugSep | 0.010 | 3.627 | 0.997 | -0.332 | 0.455 | -0.276 | 3.528 |
| 24 | WORD vs LAST | 2018Q3→2019AugSep | 1.290 | 3.736 | 0.498 | 0.005 | 0.941 | 1.342 | 3.476 |
| 24 | BAG vs LAST | 2018Q4→2019NovDec | -0.820 | 3.801 | 0.682 | 0.163 | 0.340 | -0.657 | 3.725 |
| 24 | WORD vs LAST | 2018Q4→2019NovDec | -3.327 | 3.737 | 0.092 | 0.021 | 1.084 | -3.305 | 3.518 |
| 168 | BAG vs LAST | 2018Q3→2019AugSep | -0.793 | 2.746 | 0.575 | -0.372 | 0.586 | -1.119 | 2.616 |
| 168 | WORD vs LAST | 2018Q3→2019AugSep | 1.603 | 2.787 | 0.289 | -0.128 | 0.906 | 1.521 | 2.707 |
| 168 | BAG vs LAST | 2018Q4→2019NovDec | -0.781 | 4.495 | 0.741 | 0.175 | 0.324 | -0.606 | 4.300 |
| 168 | WORD vs LAST | 2018Q4→2019NovDec | -3.568 | 3.690 | 0.057 | 0.428 | 1.256 | -3.140 | 3.721 |

## Interprétation

- Aucun des huit termes d'association n'excède le p95 simulé sur les deux échelles. WORD Q4 2018→nov/déc2019 −3,327 pp vs p95 3,737 (p=.092) avec blocs24 ; −3,568 vs p95 3,690 (p=.057) avec blocs168. Le contraste le plus marqué décrit dans le lot précédent n'est pas exceptionnel au seuil descriptif 5 %, encore moins à .00625 pour la famille des huit tests.
- La composition et la variation totale sont elles aussi sous leurs p95 correspondants. Les termes empiriques d'association peuvent dominer l'identité de dérive même quand le contraste global est compatible avec cette nulle de réattribution. Ne pas considérer le changement associé comme un régime identifié.
- L'hypothèse d'échangeabilité entre époques n'est pas prouvée, et blocs168 contiennent moins de blocs et une troncature différente ; le placebo ne simule pas un vrai déploiement. Ce n'est pas un verdict de stationnarité. P-values ne contrôlent pas toute la campagne.
- En combinaison avec J+1 (un contraste sur quatre au-dessus p95 mais non après correction), pas de preuve robuste dans ces diagnostics d'une dérive détectable sur ces états. Chercher variables de régime causales distinctes ou puissance statistique sur cohortes indépendantes, pas retuner cette décomposition. Réserve fermée, aucun 60% confirmé.
