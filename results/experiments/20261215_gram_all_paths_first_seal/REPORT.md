# GRAM · Une perturbation à la fois peut donner un faux certificat

[Protocole](PROTOCOL.md) · [Code](check.cjs) · [Agrégats](metrics.json). Sur **3 125** mots, le parseur nominal émet 700 fois. Le témoin qui perturbe les coordonnées une par une certifie la stabilité de 65 premières frontières. **Aucune des 65 ne résiste aux perturbations conjointes** dans la grille choisie. À l’inverse, ce témoin rate aussi 850 possibilités d’émission qu’une combinaison fait apparaître.

- Exemple : milieux `[2,0,−2,−2,−2]`. Une perturbation isolée garde la clôture au 3e point. En perturbant conjointement, la première frontière peut être 3, 4, 5 ou absente.
- Pourquoi aucune émission n’est certaine ici : dans chaque intervalle entier de rayon 1 centré sur −2 à 2, il y a au moins un niveau parmi −1 et +1. On peut donc choisir une réalisation complète à **deux niveaux**, sans descente stricte en deux pas. Le zéro de la grille n’est pas une propriété générale de la méthode. Hors grille, `[3,0,−3]` avec le même rayon certifie bien la première frontière au 3e point et la conserve lorsqu’on prolonge le mot.
- Les états dédupliqués concordent avec l’énumération sur **15 625 préfixes**. Sur marché, la sonde D1 à une coordonnée mesure une sensibilité locale : elle ne peut pas exclure une frontière différente sous perturbations conjointes. Le prochain contrôle utile consiste à mesurer la largeur réelle de l’incertitude avant d’exiger un certificat.

Rejeu `node check.cjs`. Aucun prix, aucun fit, aucun score de prévision.
