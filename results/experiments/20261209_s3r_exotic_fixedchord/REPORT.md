# H1-833 · FIXEDCHORD — trois témoins fixes rendent la coupe possible

Avec un témoin mobile, [le lemme H1-832](../20261209_s3r_exotic_chordwitness/LEMMA.md) interdit que l’écart maximal change de côté sans changer de témoin. On fige ici les trois premières clôtures ; l’ancienne extrémité n’entre jamais dans le groupe de témoins. Le mécanisme devient possible : **1 408 fermetures (3,21 %)** en minute et **426 (0,97 %)** en 5 min, contre zéro sous la règle impossible. Sur les fenêtres TRAIN complètes 2013–16, le bras strict ferme **5 089 fois sur 34 619 (14,70 %)** : la fréquence n’est pas stable entre périodes.

| Même MONITOR, TRAIN long | Heures avec coupe | Fermeture médiane | Direction H+1 équilibrée |
|---|---:|---:|---:|
| CUT | — | — | 55,714 % |
| Même témoin fixe maximal, 1 min | 1 408 | 7 min | 55,714 % |
| Témoin maximal sans exigence d’identité | 18 857 | 6 min | 55,705 % |
| Troisième témoin fixe, sans maximalité | 21 167 | 6 min | 55,617 % |
| Même témoin fixe maximal, 5 min | 426 | 25 min | 55,735 % |

La règle minute change six décisions contre CUT, pour **+0,00013 point** et un IC [−0,012 ; +0,012] point. Ni la version minute ni le petit dépassement nominal à 5 min n’établissent un gain. L’audit démontre une différence de construction : le token est désormais affecté dans l’historique, mais n’améliore pas la direction. TWIN n’est pas touché et CUT reste intact si ouvert.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/fixedchord_h1_833.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/fixedchord_h1_833.py exotic833/a`. Or prévu sur support apparié, réserve fermée, aucun ordre.
