# GRAM — le signe forcé du duo alterné est toujours une inversion

L'audit sur BTC avait trouvé zéro exception. Le parcours exhaustif des états accessibles depuis le masque initial étend le résultat à **toute longueur de mot** : voix 011 et 0101, 13 états accessibles munis de la dernière lettre, dont 3 avec plusieurs parcours encore possibles et une seule lettre suivante. Dans ces 3 cas, cette lettre est exactement l'opposé de la dernière. La propriété reste vraie sur les états de première clôture. Les zéros neutres laissent l'état intact.

Ce n'est pas une identité universelle de toutes les grammaires à deux voix : avec la seconde voix 0011, 69 états sont accessibles et le préfixe `0001` force `1`, pas son opposé. En outre, pour le duo alterné, la **frontière** ne se réduit pas aux deux dernières lettres : `11` reste ouvert, `111` ferme, avec le même suffixe `11`. Le résultat levé est donc uniquement l'originalité du **signe prédit**, pas celle du moment où on l'émet.

Le parcours visite toutes les transitions jusqu'à fermeture du graphe, avec élimination des masques impossibles et déduplication par état fini. Deux exécutions identiques ; `node research/trame_parallel/gram_duo_symbol_alias.js`. Aucun prix ni score directionnel.
