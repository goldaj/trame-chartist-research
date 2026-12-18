# TRAME H+1 : contrastes signés sur quatre échelles

**Pas de gain.** À dates identiques, les contrastes réels obtiennent **54,809 %** contre **55,308 %** pour CUT, **54,898 %** pour les seules mesures statiques, **54,831 %** après permutation et **54,908 %** après séparation des minutes paires et impaires. Écart apparié à CUT : −0,499 point, IC 95 % par blocs journaliers [−0,779 ; −0,216].

| Variante | 2020 | 2021 | Réparées / introduites contre CUT |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | — |
| Statiques | 56,420 % | 53,397 % | 282 / 367 |
| Contrastes réels | 56,496 % | 53,151 % | 306 / 406 |
| Mélange complet | 56,470 % | 53,214 % | 330 / 427 |
| Minutes entrelacées | 56,626 % | 53,216 % | 339 / 424 |

Ce n'est pas le nombre de bascules qui manque ici : 712 positions changent, dont 306 réparations pour 406 erreurs introduites. Ni la chronologie ni la décomposition multi-échelle de ce test n'améliorent la référence. 26 277 heures TRAIN, 17 520 MONITOR ; labels et fixtures vérifiés, réserve 2022–26 fermée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <exotic115.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json). Empreintes avant calcul : protocole `7384ce45c1246f399b73e73b68c45cadb154792a985e59431ec79c119fbb90e7` ; code `da1edd197c98d5d30b58e749571eceebf058910172fd11805c7737fbd4231595`.
