# H1-814 MINUTELENGTH · Bougies minute et entraînement plus ancien, testés séparément
 
**Deux fois plus d’heures d’entraînement** : 34 608 origines éligibles de 2013 à 2016, contre 17 414 de 2015 à 2016. Même bloc chronologique d’évaluation pour tous les bras, **43 800 origines horaires 2017–21**, aucune réserve ouverte. Les minutes changent réellement le découpage : une première excursion est observée dans **86,99 %** des fenêtres contre **66,51 %** sur les seules bougies H1, soit **8 970 déclenchements supplémentaires**. Elles ajoutent des observations au sein de l’heure, pas des labels horaires indépendants.
 
| Lecture | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|
| Coupure sur excursion, bougies H1 | 55,630 % | 55,663 % |
| Coupure sur excursion, bougies M1 | 55,656 % | 55,665 % |
| Coupe fixe, bougies H1 | 55,628 % | 55,650 % |
| Coupe fixe, bougies M1 | 55,712 % | 55,707 % |
| CUT, même cohorte | 55,714 % | 55,714 % |
 
Plus d’ancienneté améliore le score brut de l’événementiel de **+0,033 point** en H1 et **+0,009 point** en M1. La différence M1–H1 avec le TRAIN long vaut **+0,002 point**, IC95 % par mois **−0,075 à +0,071**. L’interaction résolution × historique est −0,025 point ; aucune amélioration de direction établie, et les coupes fixes M1 sont plus proches de CUT que le déclencheur dans cet essai. Ne pas généraliser à toutes les grammaires minute ni à tout entraînement long.
 
2012 exclu de ce pilote : [inventaire minute](../../../research/data/minute_inventory_20261209.json), environ 95 % de bougies sans échange. Les bougies minute sont pinées sur les blobs et intégralement clôturées. Aucun PAXG avant son existence : une variante ne peut être comparée que sur son support séparé, pas dans la matrice 2013–16. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/minutelength_h1_814.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/minutelength_h1_814.py minute814/a`.
