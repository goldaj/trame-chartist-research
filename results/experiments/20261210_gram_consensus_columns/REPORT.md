# GRAM · Le consensus strict est déjà absent

Sur 27 colonnes ternaires, 2 donnent une médiane exclusive à chaque phrase et 21 n'en donnent aucune. Si toutes les phrases sont donatrices, chacune diffère du consensus dans une colonne donnée par une autre phrase : le filtre d’absence est redondant sur le bras strict. À longueur k fixée, le compte d’inclusion-exclusion vaut 27^k − 3·25^k + 3·23^k − 21^k. Ce n’est pas le compte des premières fermetures sur plusieurs longueurs.

Résultats : **48/19 683** à k=3 et **4 608/531 441** à k=4, aucun contre-exemple et deux exécutions identiques. Aucun fit ni nouvelle grammaire.

`node research/trame_parallel/gram_consensus_columns.js`
