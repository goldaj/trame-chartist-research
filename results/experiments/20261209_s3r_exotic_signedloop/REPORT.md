# H1-791 SIGNEDLOOP · L'orientation ne bat pas les marges

**55,690 % de précision équilibrée**, contre CUT **55,714 %** ; +0,055 point contre la permutation conjointe, IC95 % par blocs mensuels −0,035 à +0,147 point. L'aire change sur les **43 800 origines** lorsque les couples corps–mèche sont réordonnés ; la distinction géométrique est réelle, pas le gain de prévision.

| Variante | H+1 | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Marges seules | 55,707 % | 0,245557 | 376 / 383 |
| Aire orientée, ordre observé | 55,690 % | 0,245565 | 416 / 429 |
| Aire orientée, mêmes couples réordonnés | 55,635 % | 0,245551 | 422 / 460 |
| Aire absolue | 55,747 % | 0,245563 | 412 / 402 |

L'aire absolue a dix corrections nettes et +0,033 point descriptif contre CUT, trop peu pour en faire un gain confirmé. L'aire orientée ne bat pas les marges sur le Brier. L'aire est la somme antisymétrique des contributions des couples successifs dans un trajet cumulé, normalisée par le produit des longueurs absolues. L'inversion temporelle change son signe à marges égales ; les permutations conservent les couples élémentaires et leur covariance instantanée. Le test ignore les deux dernières heures avant l'origine, ne relit pas de bougie ouverte et reproduit exactement les champs après altération du futur et changement d'unité sur un exemple non nul. Bougies de Bitstamp ; même cible et seuil que CUT, 43 056 ajustées après le minimum d'apprentissage et l'embargo de 20 h. 2017–21 exploratoire ; réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Script](../../../research/token_grammar/signedloop_h1_791.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/signedloop_h1_791.py exotic791/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié.
