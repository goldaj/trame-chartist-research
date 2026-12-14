# Écho ordinal : un motif revient, pas forcément le même déplacement

[Protocole](PROTOCOL.md) · [Code autonome](check.js) · [Comptes et exemples](metrics.json)

Sur 279 936 trajectoires synthétiques, la répétition de rang émet 6 144 tokens (2,195 %), contre 32 256 (11,523 %) sans cette contrainte. Parmi les émissions strictes, 768 fronts diffèrent du témoin et 2 304 arrivent dès le sixième pas. Les tests de prolongement et de symétrie des signes passent.

À paire et front fixes, le signe de la différence des deux déplacements contredit celui de leur somme dans 2 304 cas (37,5 % des émissions) et le signe du deuxième triplet dans 576 cas (9,375 %). Il est nul dans 960 cas. Par exemple, deux triplets d’amplitudes absolues 3, 2, 1 peuvent se terminer tous deux en baisse, mais la baisse du deuxième est moins forte : son signe propre reste négatif, l’écho est positif. C’est une mesure de contraste, pas une preuve d’inversion du mouvement suivant.

Aucun test financier exécuté. Priorité scientifique avant ajustement : mesurer le support causal à durée égale sur le marché puis vérifier qu’il y a assez de décisions et de blocs indépendants ; ne pas relâcher la règle en cherchant le meilleur score du même lot. Avec `node check.js`, les fixtures utilisent les indices de clôture à partir de 1 et `[front, fin du premier triplet, écho, dernier triplet, somme]`.
