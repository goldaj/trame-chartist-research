# Identité exacte : le taux de désaccord émis est un alias de la durée

Préenregistrement `9b782e06bfdc3ebf38d55bd18acd738348afd2d3`. Le champ q = signe(2e−n), où e est le nombre de désaccords en phase0 ou le plus petit nombre sur rotations, n longueur du mot clos. Pour chaque nouveau signe, chaque compteur augmente de 0 ou 1. Leur minimum augmente aussi de 0 ou 1 (prendre une phase minimisante au pas précédent pour la borne supérieure). Au premier passage du seuil 2, e=2 exactement, puisque e≤1 au pas précédent; min2 n'empêche pas ce passage. Donc q=signe(4−n). À la fermeture forcée n=8 sans seuil atteint, e≤1, q négatif, qui est encore signe(4−8). Si seuil atteint exactement au cap, e=2, même conclusion. **Tout mot clos sur sa propre horloge vérifie q=signe(4−n).**

L'énumération de 360 mots précédents ternaires de longueur 2–5 et 6561 mots suivants de longueur 8 (2 361 960 paires par horloge, 14 171 760 tests) la confirme sans exception. Tous les 21 états (longueur2..8 × signe de somme −/0/+) sont réalisables dans cette énumération, q étant déterminé automatiquement. Sur l'univers nominal 7×3×3=63 pour ces trois champs, 42 cellules sont impossibles par identité. Ajouter le dernier signe donne au plus 42 états sur 144 nominalement utilisés par les tables précédentes, possiblement moins ; vérifier support exact avant tout changement de prior.

| Horloge / contenu | États distincts (n,s,q) | q différent de celui de l'horloge |
|---|---:|---:|
| C/C | 21 | 0 / 2361960 |
| P/P | 21 | 0 / 2361960 |
| C/P | 42 | 1071174 / 2361960 |
| P/C | 33 | 1467720 / 2361960 |

Le facteur croisé contient donc véritablement un champ non redondant, contrairement à CC/PP ; exemple précédence (0,−1), courant (−1,0,−1,−1,−1,−1), C ferme à 6 avec e=2,q=−, P sur même durée e=4,q=+. Sur P qui ferme à 3 avec courant (−1,−1,−1), C donne e=1,q=− contre P e=2,q=+. Aucun de ces nombres n'est une fréquence de marché. **Le gain apparent d'information du nouveau champ est illusoire sur sa propre horloge.** On peut réduire le codebook exactement avant entraînement ; lissage sur alphabet légal peut modifier les probabilités et n'est pas garanti équivalent aux anciennes tables. Tester séparément, ne pas promouvoir. Reproduction `node run.js`, aucune donnée marché ni réserve ouverte.