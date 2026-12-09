# H1-846 · SEAMPHASE

**L’augmentation par décalage donne 55,721 %, au-dessus de CUT à l’arrondi, sans gain établi.** Le test [H1-842](../20261209_s3r_exotic_staggertrain/REPORT.md) est reproduit avec une autre règle, SEAMLEDGER, qui sépare mouvements entre bougies et corps. Les quatre départs :00/:15/:30/:45 n’existent **qu’en TRAIN**. Les **43 800 origines :00** de 2017–21 sont inchangées ; mêmes **25 268** fenêtres fermées de SEAMLEDGER, et CUT intact sur les autres. Même historique MONITOR que H1-842 : c’est un transfert de la méthode entre grammaires, pas une confirmation indépendante.

En TRAIN 2013–16 : **1 887 groupes horaires communs** où les quatre phases ont fermé, **7 548 étiquettes chevauchantes** possibles au même poids total. Une phase adjacente change le signe de l’étiquette dans environ **29 %** de ces groupes ; au moins une des trois phases diffère de :00 dans **1 202 groupes (63,7 %)**. Le :00 à la minute est compatible avec la cible canonique pour tous les groupes complets. La dernière étiquette TRAIN précède strictement l’embargo. TRAIN court : 1 093 groupes et 4 372 étiquettes possibles.

| Régime d’apprentissage | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| CUT | 55,714 % | 55,714 % |
| :00 seulement, groupes appariés | 55,517 % | 55,614 % |
| Quatre copies de :00, poids total 1 | 55,517 % | 55,614 % |
| Une phase alternée par groupe | 55,575 % | 55,536 % |
| Quatre phases différentes, poids total 1 | 55,718 % | 55,721 % |
| SEAMLEDGER original, toutes fermetures TRAIN :00 | 55,705 % | 55,703 % |

Le témoin dupliqué reproduit exactement les décisions du bras :00. À TRAIN long, les quatre phases gagnent **+0,107 point** contre :00 apparié (IC mensuel [−0,035 ; +0,244], borne corrigée négative), mais seulement **+0,007 point** contre CUT (IC [−0,086 ; +0,097], Brier nominalement plus élevé). Il y a 433 corrections et 389 dégradations face à :00 apparié. On ne confirme pas un bénéfice robuste sur CUT ni le même comportement face à une seule phase qu’en H1-842. Aucun prix ou résultat individuel publié, aucun ordre, réserve 2022–26 fermée. Pas de nouvelle grammaire.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/seamphase_h1_846.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/seamphase_h1_846.py <sortie>`.
