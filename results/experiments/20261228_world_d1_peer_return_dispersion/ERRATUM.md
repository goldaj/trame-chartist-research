# Erratum d'exécution avant lecture des résultats

La première exécution se termine au moment de la sérialisation JSON avec TypeError int64 : la variable n des fixtures avait été réutilisée par le bootstrap pour la taille d'un segment. Correction : sauvegarder le nombre des fixtures dans une variable entière distincte avant le calcul des segments. Aucun changement de modèle, d'origines, de seuil, de graines ou de métrique ; aucun résultat n'a été lu lors de l'échec. Le protocole initial reste inchangé.
