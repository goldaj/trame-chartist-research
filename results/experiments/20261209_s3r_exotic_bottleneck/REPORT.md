# H1-810 BOTTLENECK · Un accord limité par la plus faible des deux échelles
 
La grammaire distingue une confirmation et une tension : si deux échelles vont dans le même sens, l’intensité retenue est celle de la moins convaincante ; si elles s’opposent, le même minimum mesure la tension. Parmi les 43 056 fenêtres ajustées, **58,79 %** ont au moins une tension et **99,79 %** changent au moins un champ par rapport au produit des deux amplitudes.
 
| Lecture | Exactitude équilibrée sur 43 800 h | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Minimum | 55,616 % | 0,245493 | 638 / 681 |
| Produit, mêmes champs | 55,596 % | 0,245495 | 574 / 626 |
| Marges seules | 55,596 % | 0,245525 | 484 / 536 |
| Deuxième échelle retardée | 55,628 % | 0,245529 | 526 / 564 |
 
Le minimum change beaucoup l’encodage mais ne gagne pas face au produit (**+0,020 point**, IC95 % −0,041 à +0,079), et reste sous CUT. **Variante or, 9 858 heures appariées : 54,008 % contre 53,979 % en USDT et 54,157 % CUT**. Or–USDT +0,029 point, IC95 % −0,229 à +0,273 ; aucun effet établi. Témoin produit USDT 54,030 %. Cible BTC/USD inchangée, pas de PAXG avant son listing. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/bottleneck_h1_810.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bottleneck_h1_810.py bottle810/a`.
