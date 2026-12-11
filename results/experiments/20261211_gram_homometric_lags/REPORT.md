# GRAM — Ambiguïté des distances entre pics

Deux énumérations concordantes. Avant 12 positions, aucun histogramme ne décrit deux formes non miroirs. À 12, 13 et 14 positions, respectivement 2, 6 et 12 histogrammes ambigus. Exemple minimal : `100101000111` et `101011000011`, deux suites de six pics, même histogramme des distances et aucune égalité après inversion. Sur 8 192 mots de 14 positions qui commencent par un pic, 128 (1,56 %) ferment, dont 32 à 12, 48 à 13 et 48 à 14.

La fermeture signale une perte d’identifiabilité de la forme, non une direction. Comparer à durée et nombre de pics constants, tester un témoin fréquence sans ordre et contrôler la couverture TRAIN avant tout fit. Pas de score de marché ; réserve fermée.
