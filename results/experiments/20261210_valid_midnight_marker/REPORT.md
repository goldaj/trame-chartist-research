# VALID · Précontrôle de minuit pour les nouvelles expériences quotidiennes
Sur trois dates, dont les deux dates synthétiques aux changements d’heure américains, les deux agrégateurs indépendants sélectionnent de 01:00 UTC à minuit suivant en temps de **clôture**. L'agrégat cible vaut **7**. Le témoin décalé, qui sélectionne pourtant autant de bougies, donne **100**. Modifier la première bougie future ne change pas le jour évalué ; retirer une bougie invalide le jour.

Le test est réutilisable en local avant un nouvel ajustement D1, sans données marché et sans réécrire les expériences historiques. Deux replays identiques. Depuis la racine : `PYTHONPATH=. python research/trame_parallel/valid_midnight_marker.py`.
