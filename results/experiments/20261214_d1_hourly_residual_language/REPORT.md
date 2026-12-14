# Les erreurs horaires ont un ordre, mais ne battent pas TWIN

**50,557 %** pour les écarts ordonnés contre **49,579 %** pour prix/décisions seuls, **48,777 %** pour les écarts permutés et **55,066 % TWIN**, sur **1 093 j** appariés. L'amélioration face au témoin simple ne passe pas au Brier (.25120 contre .25072). Le bras ordonné corrige 279 erreurs mais en ajoute 305 face à TWIN. Aucun modèle promu.

728 jours d'entraînement ; l'étiquette quotidienne qui clôture à la première origine du monitor est purgée. Chaque erreur horaire a eu une heure entière pour être observée ; l'unique trou horaire exclut deux origines quotidiennes, sans interpolation. Trois fixtures UTC passées, contrôle explicite du dernier temps utilisé et rejet des fenêtres discontinues. Rejeu `OPENBLAS_NUM_THREADS=1 python replay.py RACINE_DES_EXPORTS_FIGÉS`, hash des deux références intégré. Pas de résultats par cas ni de réserve ouverte.
