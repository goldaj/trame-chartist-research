# GRAM — Une révision change le sens du contraste sans modifier le dernier niveau

**243 chemins**, **1 215 préfixes relus sans aucun changement**. Des 486 publications de révision, 324 changent effectivement la valeur ; dans 252 cas le contraste entre les deux périodes les plus récentes change de signe au sens large, dont 36 inversions strictes et 216 passages par zéro ou depuis zéro. Le dernier niveau est pourtant inchangé dans tous ces cas ; le témoin qui suit ce niveau uniquement ne peut pas représenter le retournement. Si l’on substitue le millésime final avant sa disponibilité, **654 emplacements** de la fixture présentent une valeur ou un contraste différents. Ce témoin faux vérifie que le test détecte la fuite.

Exemple : A=0, B=0 ; révision de A sans changement ; première publication C=1, donc C−B est positif. Quand B est révisé à 2, le contraste devient négatif sans changement de C. Le nouveau mot représente séparément une **révision en hausse** (+) et un **contraste maintenant négatif** (−). Inutile de fabriquer une variation de C. Le nombre d’éditions indépendantes doit rester distinct du nombre de bougies où ce mot reste le dernier disponible.

Reproduire : `node check.js`, [protocole](PROTOCOL.md). Les fréquences de grille ne s’extrapolent pas aux macro-séries ni aux prévisions BTC.
