# GRAM · LATENCE-MOMENT

Un corps déclaré neutre peut couvrir une petite hausse ou baisse. On ferme lorsque le moment centré dans le temps s’oppose au cumul brut et conserve son signe même si chaque lettre neutre reçoit indépendamment un signe latent. La borne est exacte : additionner les valeurs absolues des poids des neutres donne le rayon de perturbation. Les 729 mots de six lettres le confirment par énumération de toutes les affectations. Le signe du cumul n'est pas garanti par ce test.

Sur 6 561 mots de huit lettres, cette garde ferme **2 164** fois contre **4 282** pour le moment naïf ; 3 014 premières frontières diffèrent. Par exemple sept baisses et une lettre neutre créent un contre-mouvement apparent à la dernière lettre, mais attribuer une petite baisse à cette lettre peut le faire disparaître. Ce contrôle teste la robustesse du découpage à un alphabet neutre, pas la direction du BTC.

Rejouer : `node research/trame_parallel/gram_neutralmoment.js`. Deux sorties identiques.
