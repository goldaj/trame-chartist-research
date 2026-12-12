# GRAM — Comparer les fenêtres, pas seulement la date imprimée

[Protocole](PROTOCOL.md) fd84a86, `python check.py`. Sur 61 paires synthétiques de fenêtres de même durée et même étiquette civile, **1** a les mêmes deux bords, **46** ne coïncident que partiellement et **14** sont disjointes ou se touchent. Un témoin par date seule joint les 61 indistinctement. Chaque fenêtre se décompose exactement en heures communes + heures exclusives, sans supposer de prix dans ces segments ni de reconstruction de rendement. La fraction de recouvrement porte sur l'union des intervalles, l'âge de chaque donnée est exposé séparément.

Les fixtures de séances de 4, 7 et 24 h distinguent inclusion et identité ; avant la plus tardive des admissions le token de paire est absent. Le but est de ne pas faire passer un marché fermé ou une heure décalée pour une cote synchrone. Les nombres sont ceux de la grille, pas d'un calendrier GLD/crypto observé. Aucun score, aucune réserve.
