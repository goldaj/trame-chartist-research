# H+1 — Le lot Bitfinex est un instrument de qualification, pas la couverture finale

Référence CUT **55,714 %** sur 43 800 origines. Une correction dans la classe la moins peuplée (sur 21289 et 22511 origines) donne le plus grand gain unitaire possible. Même si chaque origine du panel correspondait à une erreur de cette classe et qu'on la corrigeait sans dommage, sous la règle d'une décision par fenêtre :

- 276 fenêtres brutes : plafond **56,362 %** ;
- 432 fenêtres (plan complet, toutes utilisables) : plafond **56,729 %** ;
- Il faut au moins **1825 corrections parfaites** pour 60 %. À 20 % du gain unitaire maximal réalisé net par origine exposée : 9124 origines ; à 10 % : 18248.

Cela ne juge pas la qualité du flux. Le panel doit d’abord vérifier un mécanisme et son comportement au regard de témoins plus simples ; s'il y a un effet, le mesurer sur une source plus dense, avec une horloge recevable. La borne ne s'applique pas à un signal différent étendu à d'autres origines. Aucun appariement de labels aux fenêtres ni entraînement. Pas de réserve consultée. Gel `95f5f051c69c454f5aaed3ab0a1eae7ace415600`, rejeu `OPENBLAS_NUM_THREADS=1 python run.py CHEMIN_PRÉVISIONS_CUT_GELÉES`.
