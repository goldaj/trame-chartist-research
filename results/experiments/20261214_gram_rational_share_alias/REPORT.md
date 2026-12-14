# GRAM · L’aire de retour est le dernier pas inversé dans 88 % des émissions synthétiques

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes et exemples](metrics.json)

Sur 65 536 chemins, 37 594 émettent. Parmi eux 30 738 excursions restent d’un seul côté de la fraction de retour : **l’aire est alors nécessairement de signe opposé au dernier pas**. En effet, si le pas final est positif, il augmente U et S de la même quantité et fait monter U/S ; s’il est négatif il n’augmente que S et fait baisser U/S. Le dernier écart avant clôture est donc opposé au pas. Si tous les autres écarts non nuls ont le même signe, leur somme le conserve.

6 856 excursions ont des écarts des deux signes. Même là, 2 372 conservent l’alias ; les 4 484 restantes ont une aire nulle (2 560) ou du même signe que le dernier pas (1 924). Deux chemins de même durée et au même ratio 1/4 peuvent donner successivement des écarts −6/+3 ou −3/+6, conduisant aux deux signes d’aire même si le dernier pas est négatif dans les deux cas.

L’[opposition observée autour de 89 % sur H+1](../20261214_h1_rational_share_reentry/REPORT.md) est donc compatible avec un mécanisme géométrique simple. La suite rigoureuse est de comparer uniquement les excursions traversantes à front et activation identiques, sans faire d’une aire opposée au pas une preuve indépendante. Ce filtre se décide au front, pas en lisant l’avenir. Aucun score de prévision, uniquement des chemins synthétiques.
