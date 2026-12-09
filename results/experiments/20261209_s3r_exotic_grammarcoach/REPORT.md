# H1-859 · GRAMMARCOACH

Cette alternance **change bien de grammaire**. Sur les 43 800 origines, elle sélectionne TRIPARETO dans 15 560 cas et DOUBLEMANDATE dans 28 240, selon l’accord entre le bilan net et la majorité des corps de la demi-heure **précédant** celle à découper. Sur 13 549 origines, la grammaire choisie émet. Le sélecteur n'a pas choisi ses états ou ses règles sur le MONITOR.

| Même MONITOR | Direction équilibrée |
|---|---:|
| Alternance choisie en 2015–16 | **55,657 %** |
| TRIPARETO fixe (meilleur fixe choisi en 2015–16) | 55,727 % |
| DOUBLEMANDATE fixe | 55,639 % |
| Moyenne des deux | 55,699 % |
| Alternance paritaire suivant l’heure UTC | 55,697 % |
| CUT | 55,714 % |

Face à la meilleure règle fixe (préchoisie), **−0,069 point**, IC 95 % par blocs mois [−0,167 ; +0,025]. Face à CUT : −0,057 point (IC [−0,139 ; +0,020]). Aucun gain établi. Les différences de Brier en validation interne sont petites : l’état est suffisamment informatif pour décider différemment dans ce test, mais pas pour démontrer une prévision meilleure après 2016. L'absence de token dans le dialecte choisi conserve CUT, même si l'autre dialecte aurait émis.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/grammarcoach_h1_859.py). Deux sorties identiques (agrégats et prédictions privées). Ajustement précoce 17 500 heures et choix sur 17 524 heures disjointes, avant gel. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/grammarcoach_h1_859.py local_grammarcoach
```
