# Un doute entre deux paquets suffit à faire disparaître la plupart des coupes

La [coupe à ordre interne incertain](../20261213_gram_causal_bucket_envelope/REPORT.md) supposait l'ordre des paquets certain. Ici, à chaque préfixe, on autorise en plus zéro ou une transposition adjacente entre paquets déjà observés. Échanger deux vecteurs contigus `p,q` ne change que leur contribution mutuelle, de `det(p,q)` à `-det(p,q)`. On prend les extrêmes sur toutes les transpositions autorisées sans modifier le rayon des incertitudes internes.

Sur les **59 049** mêmes mots, parmi **11 408** coupes du témoin : **1 648** inchangées, **192** retardées, **9 568** supprimées (**83,9 %**). Seize cas retardés ferment dans le sens opposé au premier token : le nouveau préfixe n'est plus le même. Les bornes à préfixe fixe concordent pour les **66 429** cas avec l'énumération des ordres et les deux relectures sont identiques.

Deux mots de même histogramme et même durée donnent d'abord un signe négatif après cinq paquets. Seul `(-1,-1),(-1,-1),(0,1),(0,1),(1,1)` conserve son signe si deux paquets voisins peuvent être inversés ; `(-1,-1),(-1,-1),(0,1),(1,1),(0,1)` ne le conserve pas. On ne peut donc pas corriger le problème avec un taux d'activation global.

C'est un stress test volontairement large : il ne suppose pas que toutes les paires se chevauchent sur le marché. Pour un vrai rejeu, définir les seules inversions permises par une tolérance d'horloge qualifiée, mesurer le support net avant fit et conserver la possibilité de ne pas émettre. Aucune donnée marché ni score prédictif.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Rejouer `python run.py`.
