# VALID · Où la permutation change-t-elle les décisions ?

Avec le TRAIN long, 587 directions H+1 changent en permutant les positions 2/3 du volume : **374** là où la frontière diffère, **76** là où elle reste identique et **137** là où aucun bras ne ferme. À J+1 : 147 changements, respectivement **103**, **31** et **13**. Même sans token, un écart est possible : l'ajustement des coefficients a été fait séparément. La ventilation ne permet donc pas d’attribuer causalement les écarts de score au découpage ; pour isoler cet effet, le prochain contrôle peut garder les coefficients fixes.

Rejouer les deux expériences de syndrome, puis `PYTHONPATH=. python research/trame_parallel/valid_syndrome_cut.py <H1/private_predictions.npz> <D1/private_predictions.npz>`. SHA et agrégats seulement ; deux sorties identiques.
