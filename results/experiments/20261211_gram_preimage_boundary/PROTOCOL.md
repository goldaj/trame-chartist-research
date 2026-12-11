# GRAM — un antécédent existe sur une ligne mais pas sur un anneau

Dans une fenêtre binaire, chaque symbole observé est la majorité de trois bits voisins d'un mot latent. Deux lectures : ligne (deux bits de bord libres), anneau (indices modulo la longueur). Calculer exactement les antécédents. Fermer au premier préfixe 4–10 qui admet un antécédent sur une ligne mais plus sur un anneau, avec un antécédent circulaire au préfixe précédent. La condition n'impose pas de réviser les tokens après fermeture. Champs proposés : date de frontière et nombre d'antécédents ouverts. Contrôles : densité, durée, perte de préimage circulaire sans information de préimage ouverte, témoin de parité ou sans voisinage.

Fixture préspécifiée des 2^10 mots ; vérifier que la symétrie par opposition conserve les comptes et que les mots constants ne ferment pas. Aucun marché. `node research/trame_parallel/gram_preimage_boundary.js`.
