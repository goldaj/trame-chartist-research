# GRAM — L'arrondi de l'édition intermédiaire s'annule

[Protocole](PROTOCOL.md) 8b59a55. `python check.py`, uniquement des fixtures. Même contenu d'entrée, ordre et fenêtre ; seule la propagation de l'erreur change. La variation de compensation entre première et dernière édition a borne ±2 pb : le terme intermédiaire apparaît avec deux signes opposés. Les deux variations prises séparément ont chacune borne ±2 pb.

- Sur 729 triplets : **378** signes totaux garantis contre **180** pour le témoin naïf, soit **198** supplémentaires. Dans **100** des 198, les deux signes affichés locaux sont opposés. Les signes locaux affichés ne sont pas eux-mêmes certifiés.
- Exemple synthétique 0 → 4 → 3 pb : signe total positif garanti, même si les deux transitions se contrarient ; 0 → 4 → 2 reste indéterminé puisque le zéro est possible.
- Aux extrêmes des arrondis, aucune violation du signe garanti. Au rejeu, pas de token avant la troisième disponibilité, ni à cheval sur un trou ou le changement de méthode ; modifier une édition future ne réécrit pas le passé.

Le masque vise l'arrondi borné, pas l'erreur d'estimation des courbes. Aucune fréquence réelle ou performance prédictive déduite. Réserve fermée.
