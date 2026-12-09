# H1-831 · XAUMINIPILOT — premier essai du bid or avant PAXG, sur petit support

On utilise les trois mois vérifiés dans [XAUBROKERCLOCK](../20261209_s3r_exotic_xaubrokerclock/REPORT.md), sans charger l’archive complète ni mêler PAXG. L’or bid Dukascopy est déjà clos au moins une heure avant la donnée BTC utilisée. Soustraire son mouvement fournit une correction retardée, **pas** le rendement d’un ratio BTC/or à prix synchrones. Aucun report de cotation. TRAIN court : **441 heures** (octobre 2016) ; long : **898** (janvier 2013 + octobre 2016). MONITOR : **455 heures identiques**, en septembre 2020, cinq blocs calendaires hebdomadaires.

| Même lot MONITOR | Direction H+1 équilibrée, TRAIN long |
|---|---:|
| CUT | 55,781 % |
| BTC seul, résidu | 55,361 % |
| BTC corrigé par l’or retardé | 54,669 % |
| Correction avec or décalé d’une heure de plus | 54,900 % |
| BTC et or en champs séparés | 55,381 % |
| Calendrier seul | 56,242 % |

La correction par l’or fait **−0,691 point** contre BTC seul sur mêmes heures. L’intervalle descriptif de cinq blocs [−1,238 ; −0,216] n’est pas une preuve généralisable à d’autres mois. En champs séparés, l’or rejoint le témoin BTC seul, sans battre CUT. Remonter à 2013 améliore nominalement cette correction par rapport à octobre 2016 seul (54,669 % contre 53,327 %), mais compare deux mois non représentatifs ; ni période plus longue ni causalité de l’or ne sont établies. Ne pas promouvoir le témoin calendrier sur ces cinq semaines. Prochaine vérification : une série homogène plus longue avant cotation du PAXG, un vrai départage calendrier sur beaucoup plus de mois et une lecture BTC/or synchronisée sur des clôtures déjà disponibles.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/xauminipilot_h1_831.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/xauminipilot_h1_831.py exotic831/a`. Archives bid documentées, aucun prix, ordre ou réserve 2022–26.
