# H1-849 · TIMELAGSEAM

**Approcher l’origine d’une heure ne fait pas progresser SEAMLEDGER.** Les quatre variantes regardent les mêmes 30 minutes de longueur, avec une fin de fenêtre située 120, 30, 5 ou 1 min avant l’origine. Aucun prix de départ de cible n’a été modifié et aucune bougie à l’origine ou après n’entre dans les nouveaux champs. Le bras 1 min suppose la disponibilité d’une bougie dès sa clôture ; il n’établit ni latence opérationnelle ni possibilité d’exécution.

**5 855** fermetures communes sur 43 800 origines, **2 257** fermetures TRAIN long 2013–16 et **1 313** court 2015–16. Environ 25 000 fermetures existent pour chaque coupe prise isolément ; les bras d’âge ne corrigent que l’intersection. Le modèle d’origine sur toutes ses propres fermetures à −120 est reproduit séparément.

| Fin de fenêtre avant origine | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| CUT | 55,714 % | 55,714 % |
| −120 min, mêmes dates de fermeture | 55,642 % | 55,708 % |
| −30 min | 55,678 % | 55,684 % |
| −5 min | 55,685 % | 55,689 % |
| −1 min | 55,619 % | 55,626 % |
| SEAMLEDGER original, toutes fermetures −120 | 55,705 % | 55,703 % |

Le contraste primaire TRAIN long −1 vs −120 cède **0,081 point** (IC mensuel apparié [−0,177 ; +0,008], 165 corrections et 202 dégradations). Le −5 min a un Brier nominalement plus bas mais aucun bras ne bat la BA de CUT. C’est une comparaison à mêmes dates, avec un sous-ensemble causal de quatre fermetures ; elle ne permet pas de trancher l’utilité de données plus fraîches dans d’autres grammaires. Aucun ordre, pas une grammaire de plus, réserve 2022–26 fermée.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/timelagseam_h1_849.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/timelagseam_h1_849.py <sortie>`.
