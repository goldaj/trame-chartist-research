# GRAM — trois demandes par paire sont incompatibles ensemble

Deux bits synchrones par instant (demande, alimentation) ; la demande d'une ligne va à une paire AB/AC/BC par phase 0/1/2 de position, l’alimentation accroît le budget commun. Au premier préfixe 5–8, fermer si aucun préfixe antérieur n'était infaisable, le préfixe passé était faisable avec budget positif, et les trois demandes sont désormais positives et chacune admissible séparément mais impossibles ensemble. Les allocations A,B,C doivent être entières, positives ou nulles, de somme exactement égale au budget. Critère préspécifié : maximum des trois demandes ≤ budget et somme des trois ≤ 2×budget ; vérification par dénombrement direct. Pas de changement de phase après lecture.

Fixture 4^8, causalité sous suffixe, zéro demande et inventaire joint égal, témoin somme/quantité sans ordre ou premier défaut individuel. Aucun marché. `node research/trame_parallel/gram_pair_claims.js`.
