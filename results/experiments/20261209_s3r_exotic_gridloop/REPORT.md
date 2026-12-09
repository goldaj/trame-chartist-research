# H1-837 · GRIDLOOP

**Le premier cycle dans un graphe corps/mèches ne bat pas CUT.** Une bougie est rangée dans une grille de neuf cases. Deux cases successives sont reliées uniquement si elles sont voisines sur un seul axe. Fermer au premier lien neuf entre deux cases déjà reliées par d’autres liens. Revenir par un lien ancien ne crée pas de cycle ; revenir à une case vue peut aussi relier deux groupes auparavant distincts, ce qui distingue ce témoin. Les fixtures vérifient ces deux cas et l’irréversibilité du préfixe.

Sur **43 795 heures appariées**, 2017–21, **4 427** fermetures à la minute (10,11 %, médiane 23 min et six arêtes), contre **26** avec des bougies OHLC agrégées 5 min. La forte différence de couverture n’isole pas la granularité à nombre de transitions égal : la demi-heure contient 30 bougies contre six. TRAIN : 17 416 origines courtes dont 766 fermetures minute, et 34 619 longues dont 1 639 fermetures.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT apparié | — | 55,716 % | 55,716 % |
| Cycle minute corps/mèches | 4427 | 55,693 % | 55,703 % |
| Cycle 5 min | 26 | 55,714 % | 55,716 % |
| Cycle minute avec mèches déjà décalées | 6947 | 55,772 % | 55,709 % |
| Première revisite par arête neuve | 40950 | 55,738 % | 55,689 % |

Le modèle principal change **219 décisions** et cède 0,013 point à CUT (IC apparié par mois 95 % [−0,081 ; +0,057]). Sur toutes les 43 800 origines, **55,701 %** contre **55,714 %**. La mèche décalée et le TRAIN court donnent un meilleur chiffre nominal dans l’exploration, sans établir de signal du cycle synchronisé ni de repère indépendant. Les fragments ouverts conservent CUT. Réserve 2022–26 fermée, or non testé, aucun ordre.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/gridloop_h1_837.py), [agrégats et Brier](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/gridloop_h1_837.py <sortie>`.
