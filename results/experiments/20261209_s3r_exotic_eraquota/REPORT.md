# H1-885 · ERAQUOTA

**Doubler le nombre d’exemples comparables ne donne pas de gain établi.** Deux grammaires M1 déjà testées, mêmes règles, modèle et 43 800 origines. On rapproche les fermetures 2013–14 et 2015–16 par heure, durée, signe et fraction de bougies actives, sans utiliser le label pour choisir les exemples.

| TRAIN | AFFINESEAM | RUNRESILIENCE |
|---|---:|---:|
| Ancien apparié, 2013–14 | 55,664 % | 55,688 % |
| Récent apparié, 2015–16 | 55,707 % | 55,713 % |
| Mélange ancien/récent, même nombre de cas | 55,645 % | 55,690 % |
| Union appariée, deux fois plus de cas | 55,662 % | 55,715 % |
| Récent intégral, sans filtrage des strates | 55,629 % | 55,652 % |
| 2013–16 intégral | 55,649 % | 55,715 % |
| CUT gelé | 55,714 % | 55,714 % |

À nombre de cas égal, le mélange perd nominalement **0,062** point sur AFFINESEAM (IC par mois [−0,125 ; +0,010]) et **0,023** point sur RUNRESILIENCE ([−0,071 ; +0,023]) par rapport au récent apparié. Doubler les mélanges ajoute nominalement **+0,016** et **+0,026** point (IC [−0,044 ; +0,073] et [−0,060 ; +0,116]). Les versions anciennes seules ne battent pas non plus les récentes appariées. Cet appariement n’isole pas tous les effets d’époque, ni les strates sans support commun.

AFFINESEAM : 6 897 cas par bras simple, 89 strates communes ; RUNRESILIENCE : 10 527, 96. Le nombre de décisions de RUNRESILIENCE qui diffèrent de CUT passe de 206 pour le TRAIN récent apparié à 901 pour l’ancien apparié : mêmes tailles, décisions différentes, pas de progrès en précision. Le Brier de RUNRESILIENCE se dégrade légèrement si on double le mélange. Le fait que le récent apparié paraisse meilleur que le récent intégral est descriptif et ne valide pas une règle de sous-échantillonnage, encore moins un résultat hors période.

[Protocole avant test](PROTOCOL.md) · [Code](../../../research/token_grammar/eraquota_h1_885.py) · [Métriques et empreintes](metrics.json). Python 3.12.16/NumPy 2.3.5, deux replays identiques à l’octet (JSON et archive privée), vérification des strates et repli CUT. Rien de nouveau au registre des grammaires ; réserve 2022–26 fermée. Commande depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/eraquota_h1_885.py /tmp/trame-eraquota
```
