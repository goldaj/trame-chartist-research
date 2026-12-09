# H1-823 · OPENSEMANTICS — une clause ouverte peut modifier une prévision, même remplie de zéros

Les deux découpages et les cinq champs de chacun restent inchangés. Quand une clause est ouverte, Ridge global peut corriger CUT : zéro est en dessous de la moyenne de plusieurs champs TRAIN. Le masquer à l’application supprime strictement ces changements. Apprendre uniquement sur les clauses closes est un test à part. Toutes les origines reçoivent toujours une prévision.

| Même MONITOR, 43 800 origines, TRAIN long | Global | Appliqué seulement si close | Appris et appliqué seulement si close |
|---|---:|---:|---:|
| MEDIANBRAID | 55,692 % | 55,690 % | 55,683 % |
| UNIQUEREPAIR | 55,678 % | 55,688 % | 55,693 % |
| CUT | 55,714 % | 55,714 % | 55,714 % |

Sur les 3 733 fermetures MEDIANBRAID, le modèle sélectif est entraîné sur 1 749 fermetures en TRAIN long. La comparaison principale donne **−0,009 point** face au décodeur global (IC [−0,041 ; +0,022]) et **−0,032 point** face à CUT (IC [−0,068 ; +0,006]). Masquer les ouvertes retire 3 changements de décision à MEDIANBRAID et 21 à UNIQUEREPAIR en TRAIN long ; 55 et 193 respectivement en TRAIN court. L’unique dépassement nominal de CUT (MEDIANBRAID court, 55,722 %) reste incertain face à CUT (IC [−0,013 ; +0,031] point). La gestion explicite des ouvertes est donc utile pour l’attribution de la décision, sans gain global établi.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/opensemantics_h1_823.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/opensemantics_h1_823.py exotic823/a`. Pas d'ordre, pas de réserve 2022–26, pas de grammaire ajoutée au registre.
