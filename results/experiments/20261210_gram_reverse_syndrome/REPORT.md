# GRAM — un faux palindrome sur deux modules ferme plus tard

Pour `02020211`, la première collision non palindromique modulo 5 arrive au symbole 4, celle modulo 7 au symbole 6, la première collision simultanée au symbole 8. Le premier vrai palindrome ferme à 3. La règle double n'est donc pas le minimum ou le maximum des deux témoins, ni un palindrome exact. Cas utile d'ordre : même valeur de signature positionnelle sans même mot.

Sur **88 560 mots** ternaires de 3 à 10 symboles, la première collision double apparaît à longueur 7 (54 mots sur 2 187) ; à longueur 10, 5 952 sur 59 049 ont rencontré la frontière. Les trois contrôles doivent conserver l'alphabet, la longueur et le même contexte causal. Pas encore de test de marché ni de gain revendiqué. Deux exécutions identiques, préfixes inchangés quand on ajoute une suite. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/a9f743aed872a37b24b3829326fe9a849677248e).
