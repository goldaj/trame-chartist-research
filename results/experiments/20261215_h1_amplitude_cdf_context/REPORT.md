# H+1 — Le contexte appris améliore aussi la distribution à cinq amplitudes

Sur les mêmes deux lots de 17 520 h, seuils et alphabet figés sur TRAIN. Le score de distribution est la moyenne des Brier à quatre seuils, évalués par sens réalisé sur les distributions conditionnelles calculées pour **les deux** sens avant de connaître la réponse. Plus bas est mieux.

| Distribution conditionnelle | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquence roulante | 0,17819 | 0,19539 |
| Contexte appris puis figé | 0,17684 | 0,19845 |
| Contexte mis à jour à chaque réponse | **0,16961** | **0,19147** |

Par rapport au témoin roulant, amélioration de 0,00858 et 0,00391 (IC au-dessus de zéro sur les deux lots). Les quatre Brier ont une meilleure valeur centrale sur chacun des lots. Face au contexte figé, l’amélioration de ce score est également reproduite. Le token complet à dix possibilités (sens + niveau) est exact dans **19,12 % vs 18,46 %** et **17,83 % vs 16,85 %** ; écarts +0,65/+0,98 point avec IC mensuels positifs. Ne pas comparer ces taux aux anciens tokens à quatre possibilités qui posaient une autre question. Le sens CUT n'a pas été modifié. Prochain contrôle utile : noter la distribution marginale sans conditionner l'évaluation au sens réalisé. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
