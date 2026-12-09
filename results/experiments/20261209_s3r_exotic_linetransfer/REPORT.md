# H1-854 · LINETRANSFER

Transfert de [LINECERT](../20261209_s3r_d1_linecert/REPORT.md) à H+1. Sur **43 795 heures** communes, le certificat à trois bougies obtient **55,674 %** ; les mêmes coupes sans certificat **55,716 %**, comme CUT à trois décimales. Écart primaire **−0,042 point** (IC 95 % par blocs mois [−0,091 ; +0,005]) : aucun apport du certificat établi. Repère complet **55,714 %** ; candidat complet 55,672 % et 116 décisions changées. La dégradation confirmée à J+1 n’est pas confirmée à H+1, mais le gain escompté n’apparaît à aucun des deux horizons.

À support commun, vraies plages minute : 43 794 fermetures (médiane 6 min). Plages de même largeur centrées : 43 794 fermetures (5 min), score 55,665 %. En cinq minutes : 38 582 fermetures (40 min), 55,720 % nominal, pas un nouveau repère. Élargir TRAIN de 17 416 à 34 455 heures n’améliore pas ici le candidat minute complet (55,695 % avant extension). Diagnostics de calendrier, non validation indépendante.

La première exécution a détecté un conflit d’unité sur des bougies quasi colinéaires. [L’erratum](ERRATUM.md) a été gelé avant toute sortie : seule une contradiction verticale supérieure à la tolérance ferme le token. D1-768 préservé. [Protocole](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/linetransfer_h1_854.py). Deux résultats identiques, métriques et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/linetransfer_h1_854.py local_linetransfer
```
