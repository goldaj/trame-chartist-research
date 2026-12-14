# GRAM : la politique de mesure garde son avantage sous déplacement de distribution

Sans réentraînement, deux lectures exactes choisies en cours de chemin préservent plus d'issues certaines que deux lectures fixes. Pourcentage pondéré des chemins dont le token identifie exactement la première traversée de ±4 (temps et sens, ou absence) :

| Distribution de six pas | Adaptatif | Pas 1–2 | Pas 1–4 |
|---|---:|---:|---:|
| Uniforme | 21,07 % | 16,56 % | 7,02 % |
| Calme | 8,57 % | 5,26 % | 3,71 % |
| Dérive positive | 26,47 % | 24,97 % | 2,67 % |
| Alternance | 27,59 % | 20,39 % | 12,69 % |

L'écart le plus faible avec le meilleur témoin est de 1,50 point (dérive) ; l'entropie baisse aussi dans les quatre cas. Le support est identique d'une loi à l'autre, donc la certification de chaque séquence observée ne change pas ; seul son poids change. L'exemple montre un avantage qui ne dépend pas exclusivement des fréquences uniformes, pas une généralisation à des séries corrélées ni une précision BTC. Prochain contrôle utile : glisser la frontière de traversée en gardant la politique figée, puis comparer à des lectures en temps de transactions réelles. Aucun prix ni cible marché consulté.
