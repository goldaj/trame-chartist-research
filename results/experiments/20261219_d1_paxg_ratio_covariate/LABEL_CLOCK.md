# Vérification du raccord à la banque

Premier rejeu arrêté avant le modèle : l'assertion de concordance a échoué avec la lecture de la date de banque indiquée dans CLOCK.md. Le code du rejeu natif antérieur associe l'étiquette au minuit UTC en fin de la bougie cible. L'index de banque est donc **origine + 1 jour**, non l'origine. Reprendre avec cette seule correction et exiger une concordance intégrale ; ne toucher ni aux caractéristiques, ni aux dates d'origine, ni aux labels de marché, ni au seuil. Aucun score n'a été calculé. Dernier index de banque attendu : 31 décembre 2021 à 00:00 UTC.
