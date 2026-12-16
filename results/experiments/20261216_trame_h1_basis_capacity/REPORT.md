# Couverture Coinbase : même le correcteur parfait reste sous 60 %

Sur **17 520 heures BTC 2020–21**, l'écart Coinbase–Bitstamp n'est exploitable selon les deux horloges figées que sur **1 272 heures**. Sur celles-ci, CUT se trompe 569 fois. Corriger toutes ces erreurs, sans en ajouter et sans toucher les autres heures, plafonnerait la précision équilibrée à **58,554 %**, contre 55,308 % pour CUT. Il faudrait encore **248 à 260 corrections parfaites inédites** selon le sens des erreurs corrigées. Le minimum de 248 suppose de sélectionner uniquement les erreurs de la classe la moins fréquente.

| Couverture autorisée | Heures | Plafond avec les réponses |
|---|---:|---:|
| Fraîche et retardée (comparaison principale) | 1 272 | 58,554 % |
| Fraîche seule (diagnostic) | 1 288 | 58,600 % |

Le plafond principal est **59,872 %** en 2020 et **57,261 %** en 2021. À densité pondérée d'erreurs identique, la règle de trois donne environ 1 839 heures couvertes, au lieu de 1 272, pour atteindre 60 % même avec une sélection parfaite. Ce n'est pas une garantie qu'élargir l'historique aidera. À couverture fixe, un meilleur décodeur ne suffit pas : il faut élargir les heures qualifiées ou couvrir des erreurs complémentaires avec une autre source.

Ce diagnostic n'entraîne aucun nouveau modèle et ne change ni CUT ni la réserve. Le score réellement observé du [pilote précédent](../20261216_trame_h1_coinbase_basis_turn/REPORT.md) reste 55,313 %. [Protocole](PROTOCOL.md), [code](run.py), [métriques](metrics.json), deux sorties identiques (SHA-256 7f49722f22fd71b6433a6ca8a5fc10da3bab78d17f0b2af0c1050336d5dc61d9). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <BASIS-TURN-H1/run.py> <répertoire-privé-du-panel>`.
