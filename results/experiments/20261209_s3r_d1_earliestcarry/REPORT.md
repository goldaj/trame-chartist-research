# D1-746 · EARLIESTCARRY — ajouter 2012 sans compter ses minutes vides

On garde exactement le découpage DIALECTCARRY : la veille choisit la relation qui ferme la clause suivante. La garde existante rend **234 jours de 2012** admissibles, dont **163** avec clause effectivement close. Exiger au moins 5 % de minutes avec un échange sur le jour courant et la veille en garde **116**, dont **87** fermetures. La couverture minute active médiane du jour courant passe de **6,53 % à 9,06 %**. Ce sont des jours d’entraînement, pas des minutes indépendantes.

| Même MONITOR, 1 826 jours | Fermetures TRAIN | Direction J+1 équilibrée |
|---|---:|---:|
| TWIN | — | 54,521 % |
| TRAIN 2015–16 | 336 | 54,241 % |
| TRAIN 2013–16 | 695 | 54,351 % |
| Ajout 2012, garde initiale | 858 | 54,715 % |
| Ajout 2012, garde stricte | 782 | 54,690 % |

La comparaison principale, ajout strict vs 2013–16, donne **+0,339 point** (IC mensuel descriptif [+0,012 ; +0,675], borne inférieure corrigée −0,037 point pour l’ensemble des comparaisons). Face à TWIN : **+0,169 point**, IC [−0,606 ; +1,006]. C’est un petit résultat favorable sur ce découpage, pas un nouveau repère ni une raison de retenir le filtre strict plutôt que l’autre. Les clauses encore ouvertes gardent exactement TWIN.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/earliestcarry_d1_746.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/earliestcarry_d1_746.py d1_746/a`. Pas d'ordre, réserve fermée, même grammaire.
