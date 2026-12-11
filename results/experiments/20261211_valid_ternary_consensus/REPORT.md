# VALID · La racine unanime d'un arbre médian n'est pas une nouvelle lettre

Rejoué indépendamment le [consensus ternaire](../20261211_gram_ternary_median_consensus/REPORT.md) par réduction de tous les triplets adjacents, plutôt que par partition récursive en trois enfants. Accord exact sur 16 384 mots, et pour chacun projections aux trois seuils de l'alphabet. **Dans les 824 fermetures, la racine finale est la médiane globale** ; la fermeture elle-même dépend néanmoins de l'ordre. Exemple de remplacement à écarter : 0102200 passe de {1,2} à {0}. Enfin 1 192 mots ont un trou entre les racines minimales et maximales : pour stocker le détail, des bornes seules ne suffiraient pas.

## Argument général

La médiane à trois commute avec tout seuillage croissant. Dans une suite binaire impaire non constante de taille ≥3 il existe un triplet adjacent mixte ; le réduire à son bit majoritaire enlève toujours un 0 et un 1, donc conserve la majorité globale. Répéter jusqu'à ce qu'elle soit constante. Il existe donc une réduction qui réalise la majorité binaire à chaque seuil. Si toutes les réductions sur l'alphabet initial donnent la même racine, celle-ci réalise la majorité à **chaque** seuil et vaut la médiane globale. L'argument n'affirme pas que pour tout mot la médiane globale est atteignable par le même arbre.

Conséquence : ne jamais compter la racine seule comme enrichissement quand il y a unanimité. Tester la frontière d'accord et, séparément, la taille et la dispersion de l'ensemble précédent. Les témoins au même masque doivent inclure la simple médiane. Deux sorties synthétiques identiques ; aucun fit BTC. [Code](../../../research/trame_parallel/valid_ternary_consensus.py) · [Métriques](metrics.json).
