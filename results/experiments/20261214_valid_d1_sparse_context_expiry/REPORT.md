# J+1 · Vieillir la confiance par type de désaccord ne suffit pas

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 239 désaccords avant 2020, puis 57/35 sur les grilles 2020/21 entières. Pas de masque de marché externe. On peut basculer chaque jour, mais seules les vérités clôturées strictement avant l’origine recalibrent le routeur.

| Règle de sélection | 2020 (366 jours) | 2021 (365 jours) |
|---|---:|---:|
| TWIN local / mémoire globale 64 | 56,652 % | **55,698 %** |
| 64 désaccords du même type | **57,046 %** | 54,253 % |
| Même type, 180 jours maximum | 56,955 % | 55,403 % |
| Table du type gelée avant 2020 | **57,046 %** | 53,637 % |
| Oracle rétrospectif de ce menu | 63,972 % | 58,974 % |

En 2021, l’expiration permet seulement **11 estimations sur 35 occasions** contre 34 pour la mémoire par nombre de cas. Ses trois bascules font une réparation et deux dégradations ; elle s’approche du repère en prenant moins de décisions, pas en corrigeant mieux. Le 64 même type fait 18/12 puis 3/8 réparations/dommages, bornes −2,627 et −3,032 points. Aucune variante validée et le menu 2021 ne peut pas atteindre 60 % même avec les réponses. Ne pas raccourcir encore la mémoire sur ce lot : chercher un menu plus diversifié et des variables qui distinguent les bonnes corrections plutôt qu’un calendrier.

Rejeu `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py TWIN_NPZ OIL_NPZ CROSS_NPZ CROSS_RARE_NPZ`. Hashs vérifiés, pas de prix, de cas individuel ni de réserve.
