# GRAM — le coût d'un appariement stable

Deux voix ordinales simultanées 0…3. Pour chaque longueur 2 à 4, apparier toutes les positions une à une. Coût partagé de l'arête (i,j) = 3 fois l'écart de niveau + distance entre positions. Un appariement est stable si aucune paire hors appariement ne voudrait toutes les deux remplacer son partenaire (préférence stricte, égalités neutres). Fermer au premier préfixe où le meilleur appariement stable coûte strictement plus que le meilleur libre. Durée, écart et nombre d'optima stables. Distinct d'un choix entre deux normes : même coût pour les deux problèmes, avec ou sans blocage bilatéral.

Fixture préspécifiée des 4^8 mots de deux voix. Comparer à l'appariement sans stabilité, mêmes inventaires, contrôle d'identité des deux voix et suffixe ignoré. Aucun marché. `node research/trame_parallel/gram_stability_price.js`.
