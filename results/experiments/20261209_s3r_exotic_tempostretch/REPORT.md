# H1-894 · TEMPOSTRETCH

**Le motif existe à la minute, mais le TRAIN M1 en contient trop peu pour l’ajuster.** Trois courses comme 1–2–1 sont reprises en 2–4–2, ou selon un autre facteur commun dépassant le seuil. La septième course atteste la fin de la sixième ; elle n’apporte pas de volume au token. Une bougie neutre casse la phrase. L’ordre simple, le tempo inchangé et l’agrégation M5 servent de témoins.

| Variante | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, rapports exacts | 1 437 | pas de fit (15) | pas de fit (33) |
| M5, rapports exacts | 230 | pas de fit (29) | 55,707 % (61 fermetures TRAIN) |
| M1, ordre des durées et changement de tempo sans proportion stricte | 13 209 | 55,625 % | 55,689 % |
| M1, durées répétées à l’identique | 9 780 | 55,782 % | 55,786 % |
| CUT gelé | repli, 43 800 origines | 55,714 % | 55,714 % |

Fermetures M1 strictes : 3,28 % des heures en 2017–21 contre 0,094 % sur le TRAIN long, un déplacement de couverture bien plus grand que le simple doublement des années. Le fit M5 long change 25 décisions et ne bat pas CUT. Seulement neuf heures ferment aux deux résolutions. Le témoin à tempo inchangé gagne nominalement 0,072 point en version longue, mais son Brier est plus mauvais que CUT, ce n’est ni le candidat principal ni un gain établi. Les replis sur CUT ne comptent pas comme essais ajustés.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/tempostretch_h1_894.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; tests de fermeture, de pause, de non-réécriture. La réserve 2022–26 est fermée ; les prédictions restent privées. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tempostretch_h1_894.py /tmp/trame-tempostretch
```
