# VALID — Il manque au moins 14 corrections au choix fixe par motif en 2021

Le [meilleur arbitrage par motif avec réponses](../20261216_valid_d1_revisit_analogue_mask_gate/REPORT.md) part de 56,246 %. Pour atteindre 60 %, il faut encore **14 bonnes directions sans nouvelle erreur** si toutes se trouvent dans la classe minoritaire (178 cas), **15** si toutes sont dans la majoritaire (187 cas).

- Si l’on garde seulement les motifs déjà autorisés par cet oracle, il faudrait annuler **14 à 15 des 16 dégradations** qu’ils font, sans perdre leurs bonnes corrections.
- Si l’on conserve ces dégradations et cherche uniquement dans les motifs écartés, chaque motif écarté n’offre que **11 réparations au maximum**. Impossible via un seul motif supplémentaire, même en le corrigeant parfaitement. Ces motifs totalisent 39 réparations possibles.

Ce n’est ni un score ni une stratégie : l’arbitre de départ connaît déjà les réponses du lot. L’exercice chiffre l’effort que devra fournir une information indépendante et ne justifie pas de calibrer de nouveaux réglages sur 2021. Pas de nouveau fit ni réserve ouverte.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json). Pour rejouer, passer en argument JSON la paire objets 2021 du plafond par motif puis des réparations par motif.
