# GRAM · MOT-TARIF

En gardant tous les sous-mots mais en pondérant les motifs par leur fréquence passée, le calcul global bat la lecture locale dans **2 289/59 049** mots. Prix sans fréquence : 1 836 ; prix unitaires : 0. Le lexique renversé conserve la fréquence totale mais modifie 2 748 frontières. Sur le mot homogène, le bigramme semble meilleur localement par lettre, mais bigramme puis lettre coûte 18 contre 15 pour le trigramme seul. C’est aussi un risque d’alias avec la simple persistance : comparer à un témoin qui détecte les répétitions homogènes avant d’attribuer un résultat à la grammaire.

Rejouer : `node research/trame_parallel/gram_tariff.js`. Deux sorties identiques. Pénalités synthétiques, pas un vrai encodage en bits. Aucun prix de marché ni résultat prédictif.
