# VALID — Prévoir un grand mouvement n’identifie pas une erreur de sens
Sur deux lots Bitstamp de 17 519 heures, la probabilité d'un gros mouvement prédite avec la concentration obtient **48,85 % et 49,00 % d'AUC** pour détecter les erreurs de CUT, à sens et quartile de confiance de CUT comparables (50 % = hasard). Avec le ratio seul, **49,58 % et 49,67 %**. Le modèle d'amplitude figé donne pratiquement la même conclusion. La faible marge CUT seule a 54,94 et 53,42 % d'AUC sur l'ensemble, mais environ 50,90 et 50,40 % au sein des strates de marge.

Connaître l'amplitude réelle après coup donne seulement **51,64 % et 51,58 %** dans ces strates. Ce témoin n'est ni disponible au moment de la décision, ni la borne d'un modèle qui connaîtrait d'autres données. On ne retourne pas a posteriori le signe de l'AUC pour annoncer un succès. Aucun basculement n'a été exécuté, aucun sens CUT modifié et aucune réserve lue ; conclusion limitée à ce filtre H+1.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats complets](results.json).
