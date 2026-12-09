# D1-757 · DAYSTAGGER

**Changer l'heure de départ augmente le nombre de fenêtres, sans dépasser TWIN.** Comme le [test horaire H1-842](../20261209_s3r_exotic_staggertrain/REPORT.md), ce pilote change uniquement l’apprentissage. La grammaire TAILRANK voit la même durée et prédit le même rendement de 24 h aux départs 00/06/12/18 h. MONITOR contient uniquement les **1 826 origines de minuit**, et les mêmes **1 414 fermetures** de TAILRANK sur ces dates. Les autres jours conservent TWIN.

En TRAIN 2013–16, **827** des 1 431 groupes complets sont fermés aux quatre phases. Utiliser les quatre phases donne **3 308** étiquettes mais ne quadruple ni le poids ni la preuve : les rendements de 24 h se chevauchent. **457 groupes (55,3 %)** ont au moins un signe différent de minuit ; aucune divergence entre le signe :00 reconstitué et le canon. TRAIN court : 406 groupes, 1 624 étiquettes si les quatre phases sont utilisées. Toute dernière fin de cible est strictement antérieure à l’embargo.

| Entraînement | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| TWIN | 54,521 % | 54,521 % |
| Minuit seulement, jours appariés | 52,496 % | 52,648 % |
| Quatre copies de minuit, poids total 1 | 52,496 % | 52,648 % |
| Une phase assignée par jour | 52,902 % | 53,097 % |
| Quatre phases différentes, poids total 1 | 53,182 % | 53,978 % |
| TAILRANK original, tous ses :00 fermés | 52,690 % | 53,656 % |

Le témoin dupliqué donne exactement les mêmes décisions que minuit seul. À 4 phases, TRAIN long : **+1,330 point** vs minuit apparié (IC mensuel [ +0,117 ; +2,559 ], borne corrigée **−0,191** ; 75 corrections et 52 dégradations) ; **+0,881 point** vs phase unique alternée (IC [−0,582 ; +2,437]), **−0,542 point** vs TWIN (IC [−1,343 ; +0,303]). Pas de preuve indépendante ni choix basé sur MONITOR. Ce test n’ajoute pas de grammaire. Aucun ordre, réserve 2022–26 fermée.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/daystagger_d1_757.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/daystagger_d1_757.py <sortie>`.
