# GRAM — Deux voix qui ne peuvent plus partager une loi de rétroaction

Deux relectures identiques de 262 144 doubles mots. **93 756 clôtures (35,76 %)** : 40 288 à longueur 7, 26 360 à 8 et 27 108 à 9. Une loi commune coûte une erreur supplémentaire dans 86 616 cas et deux dans 7 140 cas. L’échange des voies et les suffixes constants testés ne déplacent pas les clôtures.

Même première voie `000000001` ; avec `000001001` en seconde voie, pas de fermeture, avec `000010001`, fermeture. Les comptes des quatre paires simultanées, les deux derniers bits et les coûts individuels (une erreur chacun) restent identiques. La grammaire distingue la possibilité de partager une loi à trois retards, et non le simple nombre d’erreurs. À comparer à la seule erreur individuelle et à une association synchrone avant d’en tirer une conclusion sur BTC.

Reproduction : `node research/trame_parallel/gram_binary_feedback_split.js`. Aucun ajustement ni nouveau compte canonique ici.
