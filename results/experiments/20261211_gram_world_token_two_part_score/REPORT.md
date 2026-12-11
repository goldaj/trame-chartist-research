# GRAM · Le calendrier peut gagner sans mieux prévoir le contenu

Le log-score joint sépare la surprise de la **porte** (nouvelle édition ou non) et la surprise de son **contenu**. Sur les fenêtres sans édition, aucun symbole de contenu n’est recompensé. Sur les fenêtres avec édition, la perte conditionnelle divise par le nombre d’éditions, pas par le nombre total de fenêtres.

Fixture de 300 fenêtres avec 12 éditions et un calendrier synthétique qui les annonce parfaitement. Fournir le calendrier (sans le symbole) fait monter le taux exact joint de **96,0 % à 97,3 %** et baisse la perte jointe de **0,306 à 0,080 bit par fenêtre**. Le contenu ne bouge pas : **33,3 %** exact et **1,585 bit par édition**. Ces valeurs ne concernent pas BTC. Comparer calendrier connu, persistance du symbole et décodeur sur mêmes éditions distinctes. En réel, une date planifiée n’est pas une preuve de l’heure de publication en cas de report ; ne jamais fournir au modèle le vrai indicateur de l’annonce à venir.

Deux lectures identiques via le même JavaScript ; `node research/trame_parallel/gram_world_token_two_part_score.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).