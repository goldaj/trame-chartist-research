# Correction de sérialisation

Premier calcul terminé sans sortie de scores : sérialisation JSON interrompue (numpy.int64 dans les comptages diagnostiques). Conversion exclusive des scalaires NumPy via `.item()` lors de la sérialisation, aucun changement de données, prédicteur, seuil ou mesure. Rejouer deux fois le programme corrigé. Les 24 scores comprennent quatre témoins LAST/COUNT, dont le support exact du COUNT diffère de certains lots précédents (fenêtre huit signes au lieu de douze), à distinguer du nombre d'évaluations nouvelles.
