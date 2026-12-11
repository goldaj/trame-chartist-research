# D1-1141 — Contre-flux entre mèche et prix à J+1

Port UTC de la version H1-1242_v2 à fixture mixte, deux rejeux et contrôles causalité/minuit. La voie lente utilise le log-rendement, la rapide la mèche encore ouverte, sans durée finale. Il y a **9 fermetures sur 1 826 jours** (0,49 %), 13 en TRAIN long, 4 en court, 15 en étendu : seuil préfixé de 40 non atteint.

La variante n’a pas été ajustée. **54,521 % est exactement TWIN**, aucune décision différente. La version sans garde peut être ajustée mais donne 53,529 %, contre 53,588 % pour l’histogramme. Aucune promotion ni test de perturbation du seuil après constat. Pas d’entrée canonique supplémentaire pour un port quotidien non ajusté.