# H1-813 FORBIDDENWORD · L’absence d’un mot devient un champ
 
Un trigramme est retenu comme absent si ses deux bigrammes existent, mais qu’il n’apparaît pas lui-même dans les seize derniers retours. Au moins un mot de ce type apparaît dans **29 885 des 43 056 fenêtres ajustées (69,41 %)**. Le témoin à ordre permuté change le masque dans **32 444 fenêtres (75,35 %)** : il s’agit bien d’un effet d’ordre, pas uniquement de fréquence des signes.
 
| Lecture | Exactitude équilibrée sur 43 800 h | Brier | 
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Absences conditionnelles | 55,572 % | 0,245624 |
| Présences | 55,580 % | 0,245617 |
| Marges seules | 55,614 % | 0,245633 |
| Absences après permutation | 55,655 % | 0,245658 |
 
La grammaire des absences n’améliore pas la direction. **Variante or, 10 041 mêmes heures :** absences en BTC/PAXG **54,073 %**, en BTC/USDT **54,150 %**, CUT **54,276 %**. Aucune cotation PAXG avant son existence, même cible BTC/USD. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/forbiddenword_h1_813.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/forbiddenword_h1_813.py forb813/a`.
