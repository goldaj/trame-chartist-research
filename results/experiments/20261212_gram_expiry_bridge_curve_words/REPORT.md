# À cadence identique, les échéances changent le sens des mots

[Protocole](PROTOCOL.md) · [Code](check.py). **19 683** triplets synthétiques de trois séances, avec un changement d’échéance lors du premier passage. La comparaison par première paire d’échéances communes et la comparaison par rang proche produisent **3 510 fermetures chacune**. Elles diffèrent néanmoins sur la présence d’une fermeture dans **5 436 cas**. Mesurer seulement la cadence aurait masqué le contraste.

Au roulement, les lettres divergent dans **11 016** cas ; **5 184** ont des signes opposés. Dans **2 916** cas, le ratio des contrats communs ne bouge pas, mais le témoin par rang voit un mouvement. Exemple : avant, échéances 1,2,3 aux niveaux 1,1,2 ; après, 2,3,4 aux niveaux 1,2,1. Le ratio 3/2 est toujours 2 ; le lecteur sans identités compare à tort 1 à 2. Si le ratio 3/2 monte ensuite à 3, ce lecteur croit obtenir deux hausses consécutives alors que la paire comparable n’en a qu’une.

Tests : ratios vérifiés par arithmétique rationnelle, invariance à une mise à l’échelle positive distincte par séance, préfixes inchangés, paire absente ou prix non positif rejetés. Cela identifie un piège de représentation, pas un effet directionnel. Pour VX ou Brent, identifier échéance et devise et dater la disponibilité réelle avant de former un token. Pas de prix de marché, de fit, de score ni de réserve.
