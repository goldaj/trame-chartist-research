# H1 — le vote entre demi-heures ne transfère pas le résultat J+1

Le vote 4/6, appliqué aux douze corps M5 précédents, donne **55,58 % contre 56,82 %** pour CUT en 2020 et **52,41 % contre 53,81 %** en 2021 (8 760 puis 8 759 origines). Corrections/préjudices : 539/648 et 453/577. Écarts et IC95 % par semaine : **−1,24 point [−2,06 ; −0,36]** et **−1,40 [−2,10 ; −0,67]**. Brier plus élevé les deux années.

Le vote ne se distingue guère de son témoin avec seconde moitié tournée (55,58 % puis 52,26 %). Le contraste des sommes active beaucoup plus (4 578 et 4 373 contre 3 061 et 2 927) et finit à 54,22 % puis 52,13 %. Sur les 1 987/1 891 heures où vote et rotation émettent ensemble, même sens par construction (contre le déplacement cumulé) : la différence potentielle est le choix des heures, pas une direction supplémentaire.

Garde UTC standard (deux cas), seconde fixture sur mutation et trou, et test synthétique de séparation entre appariements passés. Origine et cible CUT inchangées ; M5 entièrement clôturées avec 5 min d’embargo. Aucune réserve ni optimisation. Le signal J+1 2021 prend une décision sur un autre univers de dates et n’est pas infirmé par ce test seul ; l’hypothèse commune d’un mécanisme qui se transporte d’un horizon à l’autre ne tient pas ici. [Protocole](PROTOCOL.md), [chiffres](metrics.json), `python check.py <dossier archives M1> <prévisions CUT gelées>`.
