# H+1 — Apprendre à chaque clôture : mieux que rester figé pour les probabilités en 2021, pas pour la direction

17 520 cibles BTC horaires, mêmes bougies, même seuil natif de CUT. Amorce de 8 756 observations admissibles pour la campagne. Chaque correction est un réapprentissage causal de résidus, avec fenêtre de 30 jours ; le témoin « figé » ne remet jamais à jour sa correction, mais reçoit les observations courantes et la probabilité CUT courante.

| BA directionnelle | Immédiat 2020 | Retard 7 j 2020 | Figé 2020 | Immédiat 2021 | Retard 7 j 2021 | Figé 2021 |
|---|---:|---:|---:|---:|---:|---:|
| Vote M1 | 56,281 % | 56,454 % | 56,858 % | 53,842 % | 54,037 % | 53,711 % |
| Vote M5 | 55,929 % | 55,970 % | 56,891 % | 53,327 % | 53,463 % | 53,697 % |
| Déplacement des demi-heures | 56,879 % | 56,754 % | 56,830 % | 53,823 % | 53,760 % | 53,807 % |
| CUT sans correction | 56,830 % | 56,830 % | 56,830 % | 53,807 % | 53,807 % | 53,807 % |

La mise à jour immédiate améliore la direction contre le retard seulement pour les déplacements, de +0,124 et +0,063 point ; aucun des six intervalles de précision immédiat–retard n’écarte zéro. En 2021, les trois variantes immédiates améliorent le Brier contre le correcteur figé (gains de 0,00236 à 0,00290, trois intervalles mensuels positifs), mais aucune ne montre une amélioration établie contre le retardé. En 2020, le vote M5 immédiat dégrade la précision contre le figé de 0,963 point, intervalle [-1,659 ; −0,300]. CUT reste la référence. Les tests quantifient cet apprentissage sur trois représentations, sans exclure d’autres familles.

Rejeu `python check.py parent.py loader.py` ; verrou H1, un fil CPU, [parent gelé](../20261216_h1_minute_halves_vote/check.py) `e7f10f315261c42d0c0324501eac38d6bacb5002`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. Empreintes du corpus minute vérifiées, mutation d’une future clôture et invariance du bras figé vérifiées, 4 000 blocs mensuels, graine 20261216. Pas de prix ni de prédiction par cas publiés, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
