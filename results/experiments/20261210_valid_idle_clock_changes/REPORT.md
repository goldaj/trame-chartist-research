# VALID — les repos déplacent des coupes, rarement les décisions

Quand la fenêtre contient une minute inactive, l’horloge minute change **1 559/12 368** frontières H+1 et **73/567** J+1 face à l’horloge des échanges. Même arrivée mais écart de durée différent : 2 168 et 111. Sans repos, les **31 432** fenêtres H+1 et **1 259** J+1 ont exactement les mêmes coupes et champs, comme attendu.

Pourtant, sur les **71** changements de décision H+1 entre ces deux modèles, **40** apparaissent sans repos, où le token est identique. À J+1, 31 sur 62. Ces écarts sans différence de token viennent de l'entraînement distinct, pas d'une frontière différente à cette origine. Avec repos, le modèle minute corrige neuf cas horaires nets mais en perd un à J+1 en nombre brut ; aucune confirmation directionnelle. [Protocole avant audit](https://github.com/goldaj/trame-chartist-research/commit/295eebc3371c39f7d1565600a4ec27f0b38c2b02), deux sorties identiques et réserve fermée.
