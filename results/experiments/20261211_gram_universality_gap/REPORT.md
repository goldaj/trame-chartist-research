# GRAM · écart d’universalité entre contigu et sous-suite

La lecture par arches et l’énumération indépendante concordent sur **9 260 préfixes interrogés**. Une arche minimale dès qu’elle contient les deux lettres autorise n’importe quelle lettre en ce rang ; si k arches complètes sont suivies d’un reste incomplet, choisir les lettres qui terminent les k arches puis une lettre absente du reste expose une sous-suite de longueur k+1 impossible. L’index est donc exact, pas une approximation de diversité.

**528/1 024 mots** (51,56 %) ferment au premier écart de deux niveaux après accord : 96, 96, 96, 116 et 124 coupes aux pas 6–10. L’inversion du mot change la date ou l’existence de la clôture dans 480 cas. `0000010101` ferme au dixième pas avec tous les triplets en sous-suite mais pas toutes les paires contiguës, tandis que `0000000111` ne ferme pas malgré les mêmes marges.

Pour le marché : comparer durée, nombre de 1, index U et F séparés, décalage d’un pas et ordre inversé. Ce n’est pas encore un score BTC. Deux rejeux identiques : `node research/trame_parallel/gram_universality_gap.js`.
