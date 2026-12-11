# Correction d’horloge avant admission

Le premier calcul utilisait le temps de **clôture cible** enregistré par RECKON/DR8 comme si c'était l’origine de prévision. Il lisait donc les 55 premières minutes sur 60 de la cible au bras récent. Les résultats de ce replay ne sont **pas admissibles**, aucune promotion ni analyse de performance.

Relancer la même hypothèse avec origine `clôture_cible − 1 h`, et clôture de la dernière bougie M1 au plus origine−5 min ou origine−3 h respectivement. Sur les mêmes 43 800 origines, vérifier que les deux bornes H1 qui définissent le label sont bien [origine, clôture_cible], et que la dernière minute de chaque fenêtre est **avant l'origine**. Une lecture de contrôle à l'ancien t−3h n’est pas nécessaire et ne change pas la géométrie des fenêtres : tenir les deux délais par rapport à la même origine. Aucun ajustement de seuil après contrôle, pas de test indépendant ouvert.
