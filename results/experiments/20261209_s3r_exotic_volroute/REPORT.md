# H1-845 · VOLROUTE

**Le choix gelé d’une grammaire selon la volatilité ne change jamais de grammaire ici.** Deux candidats (SEAMLEDGER, l'écart ouverture/clôture, et MOMENTSEAM, la ponctuation par moments temporels) sont comparés à couverture identique. Le seuil « calme/agité » correspond à une amplitude haut/bas horaire de **1,26 %** en 2013–14. L’heure de contexte précède les chemins de 30 minutes. Choix fixé sur **4 305** origines distinctes de 2015–16, avec un score autonome à intercept TRAIN commun, et sans prétendre connaître les probabilités CUT de cette période. Les paramètres des décodeurs sont ensuite recalculés sur 2013–16 avant embargo, sans rouvrir le choix.

| Régime interne | Origines | Brier autonome SEAMLEDGER | Brier autonome MOMENTSEAM |
|---|---:|---:|---:|
| Calme | 3 490 | 0,250019 | 0,250005 |
| Agité | 815 | 0,249315 | 0,249301 |

Le même candidat (MOMENTSEAM) est retenu de peu dans les deux cas, donc **zéro bascule** entre parseurs sur **18 454 heures appariées** en MONITOR 2017–21 ; route décalée et choix universel = mêmes décisions. Hors intersection, toutes les lignes conservent CUT.

| Variante | BA sur les 43 800 origines |
|---|---:|
| CUT | 55,714 % |
| Sélecteur gelé = MOMENTSEAM | 55,692 % |
| SEAMLEDGER constant | 55,718 % |
| Moyenne des deux | 55,707 % |

Sur l’intersection, route **55,707 %** contre CUT **55,760 %**. Défaut **−0,053 point** (IC mensuel [−0,142 ; +0,040]) avec 35 corrections et 45 dégradations. L’expérience ne démontre ni qu'aucun sélecteur causal ne peut être utile, ni qu'une alternance aurait aidé : ici le contexte testé n'a pas donné deux gagnants différents. Les chiffres internes ne sont pas un score CUT ni une promesse de généralisation. Pas de nouvelle grammaire, aucun ordre, réserve fermée.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/volroute_h1_845.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/volroute_h1_845.py <sortie>`.
