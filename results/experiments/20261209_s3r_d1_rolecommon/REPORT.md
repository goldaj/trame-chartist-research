# D1-762 · ROLECOMMON

**L’écart minute/5 minutes ne se retrouve pas sur les jours où les deux découpages ferment à la même heure.** [ROLEBRAID](../20261209_s3r_d1_rolebraid/REPORT.md) comptait 1 058 fermetures à la minute et 1 047 à 5 min ; dans les faits, **677** sont communes, **381** uniques à la minute, **370** uniques à 5 min. Parmi les 677 jours communs, seuls **154 (22,75 %)** ferment aussi à la même heure.

| Masque identique TRAIN et MONITOR | Dates de correction MONITOR | BA minute TRAIN long | BA 5 min TRAIN long | BA TWIN |
|---|---:|---:|---:|---:|
| Fermeture aux deux résolutions | 677 | 53,546 % | 54,495 % | 54,521 % |
| Fermeture aux deux résolutions et à la même heure | 154 | 54,487 % | 54,495 % | 54,521 % |

BA sur les **1 826** cibles journalières, toutes les autres dates restant sur TWIN. Sur les 677 dates, le 5 min donne nominalement **+0,949 point** face à la minute (IC mensuel [−0,315 ; +2,361]), avec 57 corrections et 41 dégradations ; il ne bat pas TWIN. Sur les 154 dates à heure égale, l’écart tombe à **+0,008 point** (IC [−0,433 ; +0,486], 9 corrections et 9 dégradations). Ce contraste ne prouve pas que le timing explique toute la différence : le deuxième masque réduit et change aussi le sous-groupe et le lot d’apprentissage. TRAIN long : 557 fermetures communes, 133 à heure égale. TRAIN court : 280 communes, seulement 59 à heure égale, sous le seuil pour cette seconde analyse. Les résultats conditionnels sur les dates de fermeture sont fournis séparément et ne constituent pas une mesure de performance globale.

Pas de nouvelle grammaire, pas de signal établi, aucun ordre, réserve 2022–26 fermée. [Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/rolecommon_d1_762.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/rolecommon_d1_762.py <sortie>`.
