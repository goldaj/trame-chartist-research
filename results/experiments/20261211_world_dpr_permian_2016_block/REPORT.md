# WORLD — Huit éditions du DPR fin 2016, sept mois cibles appariés

Les éditions [mai](https://www.eia.gov/petroleum/drilling/archive/2016/05/) à [décembre](https://www.eia.gov/petroleum/drilling/archive/2016/12/) sont qualifiées : 8/8. Le premier lecteur éliminait trois valeurs négatives imprimées entre parenthèses ; le [second](../../../research/trame_parallel/world_dpr_permian_2016_block_v2.py) les lit comme négatives, sans changer l’horloge, l’unité ou les lignes prises. Deux relectures identiques.

**Cinq recouvrements sur sept** ont une révision du niveau du même mois cible, entre −33 000 et +26 000 barils par jour à la précision publiée. Le passage juillet–août inverse le signe du delta mensuel imprimé, mais **ne révise pas le niveau du mois d’août** : les deux imprimés portent sur des paires de mois différentes. Cet exemple impose de séparer, dans le token, révision d’un même mois et mouvement projeté entre mois.

Aucun modèle ni heure de parution supposée. En prochaine étape, compléter la couverture avant 2017 pour pouvoir entraîner sans recycler ces mêmes dates.
