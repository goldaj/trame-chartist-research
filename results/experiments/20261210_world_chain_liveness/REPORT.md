# WORLD · Le silence du journal on-chain ne détecte pas les blocs manquants
Sur 7 736 fenêtres horaires, deux lacunes observées dans les hauteurs affectent quatre fenêtres. Deux seulement sont reconnaissables à l'origine par le saut de hauteur déjà visible. Ajouter une alarme au-delà de 30, 60 ou 120 minutes sans arrivée ne retrouve aucune des deux fenêtres restantes. Le seuil 30 minutes ajoute **392** faux signaux, 60 minutes en ajoute **19**, 120 minutes n'en ajoute aucun sur cet échantillon.

Les lacunes sont peu nombreuses et définies après observation de la hauteur suivante. Seul un journal canonique d’un observateur est audité ; les valeurs ne décrivent ni le débit du réseau entier ni les réorganisations. Pour le token monde, rendre séparément l'âge des données et la qualité du flux : une minute sans publication n’est pas à elle seule une preuve d’absence. Aucune prévision de BTC.

Source épinglée et deux relectures identiques via `PYTHONPATH=. python research/trame_parallel/world_chain_liveness.py`. Aucune réserve ni données individuelles publiées.
