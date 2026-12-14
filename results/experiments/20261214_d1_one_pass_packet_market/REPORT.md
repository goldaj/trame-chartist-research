# J+1 · Un dépassement fait jeu égal avec le simple inventaire

Sur les **365 mêmes jours de 2021**, 138 fenêtres ferment avec la pile stricte, 164 avec un unique dépassement, 166 avec le témoin sans ordre. Aucune avance sur une fermeture déjà atteinte ; les **26** nouvelles fenêtres touchent **13** erreurs TWIN. Même un oracle qui corrigerait toutes ces erreurs sans dommage plafonne à **59,214 %** sur ce lot, en se limitant à ces seules nouvelles dates.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Pile stricte | 55,978 % | 0,244924 | 20 / 19 |
| Un dépassement | 56,767 % | 0,244094 | 24 / 20 |
| Inventaire | 56,767 % | 0,243972 | 24 / 20 |

Le dépassement améliore le point estimé de **1,070 point** contre TWIN, mais l'intervalle exploratoire **[−1,901 ; +3,572] points** inclut zéro. Les deux bras élargis ont le même score équilibré et les mêmes totaux ; l'inventaire simple a le meilleur Brier. L'ordre supplémentaire n'est donc pas justifié. Ce lot est déjà exploratoire et ne reproduit pas une période indépendante du programme.

363 cibles TRAIN 2020, médiane d'amplitude et pente ajustées uniquement sur elles. Précontrôle UTC à trois dates, conservation exacte de TWIN lorsque le bras est ouvert, réserve 2022–26 intacte et aucun résultat par jour publié. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
