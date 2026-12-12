# Bougies minute : une cible horaire répétée ne devient pas 60 cibles

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py`, bootstrap multinomial équivalent au rééchantillonnage stratifié des différences appariées. Fixture, pas un score BTC.

| Unité rééchantillonnée | Quantité | BA repère / candidat | Gain | Intervalle percentile 95 % du gain |
|---|---:|---:|---:|---:|
| Cible indépendante de fixture | 200 | 55 % / 65 % | +10,00 pts | +0,49 à +19,50 pts |
| Ligne, à tort | 12 000 | 55 % / 65 % | +10,00 pts | +8,74 à +11,25 pts |

Le décompte par ligne divise artificiellement la largeur par environ **7,6** sans changer la précision. Les deux intervalles excluent zéro sur cette fixture ; seul l'intervalle naïf permettrait de prétendre à un gain d'au moins cinq points. Même si toutes les décisions par rapport au repère diffèrent, des copies exactes restent 200 grappes de 60 lignes, pas 12 000 cibles. Ne pas prendre 200 pour une taille effective universelle sur le marché : même les cibles uniques peuvent être dépendantes.

Pour TRAME : entraîner avec plus de vues minute si utile, mais isoler les frontières et choisir les plis, la métrique et les blocs de validation au niveau de la décision réellement visée. Les cibles minute distinctes à rendement glissant peuvent aussi dépendre les unes des autres ; elles nécessitent des blocs temporels, pas une simple déduplication. Ceci n'établit aucun défaut dans un rapport historique et ne modifie aucun résultat. Réserve fermée.