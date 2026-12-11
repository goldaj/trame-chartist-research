# GRAM — le budget qui fait perdre une place

Sur un flux ordinal strictement positif, cumuler par position modulo trois depuis le début de fenêtre. Au premier préfixe 5–8, fermer si une phase perd une unité lorsque le budget d’allocation par plus forts restes passe de 4 à 5. Fixer la priorité de phase en cas d’égalité; ne pas relire les symboles après clôture. Ce n’est ni une inversion de concentration ni un vote de rang.

Fixture préspécifiée : tous les 4^8 mots sur 1–4, comparer aux plus fortes moyennes successives (quotients m/(attributions+1)), à un facteur commun ×3, aux mots constants, et rechercher deux permutations de même inventaire avec frontière différente. Compter la première clôture, le perdant et les échecs. Aucun fichier de marché. Suite éventuelle : normaliser l’amplitude causale par rangs TRAIN, comparer histogramme complet, durée seule, allocation monotone et phase agrégeant toutes positions.

Rejouer : `node research/trame_parallel/gram_seat_loss.js`.
