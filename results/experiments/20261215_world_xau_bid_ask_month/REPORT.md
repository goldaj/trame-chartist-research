# XAU/USD : bid et ask ne donnent pas toujours le même signe horaire

Les deux fichiers minute de juin 2020, à la même révision, couvrent exactement 43 200 minutes. À la clôture minute, ask est toujours supérieur à bid ; l’écart médian est 0,527 USD (5ᵉ–95ᵉ percentiles 0,264–1,724 USD). Aucun désaccord d’activité sur les 720 heures.

Parmi 483 paires successives d’heures actives, les rendements close-to-close ont 18 signes opposés (3,73 %). Dans les créneaux ouvrés 06–18 UTC selon l’heure de début de la deuxième bougie, 8/264 (3,03 %) sont opposés. Le côté de cotation modifie donc la cible observée de quelques pourcents même si l’horloge ne change pas. Pas de modèle entraîné, pas d’inférence sur les coûts effectivement payés. Entrées du script : CSV bid puis ask originaux.
