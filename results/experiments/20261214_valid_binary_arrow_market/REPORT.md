# VALID — le motif orienté reste peu fréquent sur Bitstamp

Sur 8 759 mots M5 alignés à l'heure UTC en 2021, la règle ferme **113 fois (1,29 %)**, contre **93,23** sous ordre uniforme à nombre de hausses conservé. Signe +/− : 55/58. Dix fermetures avec mêmes trois bits aux extrémités. Les 113 survivent à l'exclusion des mots où un retour est nul. L'écart au témoin mesure une structure d'ordre, pas un score et pas une preuve indépendante d'un effet directionnel.

Sur les 43 795 fenêtres M1 de douze minutes, 491 ferment (1,12 %) dans **481 heures distinctes** ; attendu 470,59 avec leurs histogrammes. Elles bénéficient de cinq chances par heure au lieu d'une. Ne pas attribuer automatiquement ces 481 heures à une grammaire plus efficace. Les épaules de mois et fenêtres complètes sont comptées sans combler de trou ni lire la clôture 2022.

Avant un ajustement H+1, comparer le nombre d'erreurs CUT accessibles sur le masque à des témoins appariés par cadence. Aucun label ni ajustement ici. Reproduction : `python valid_binary_arrow_market.py BTCUSD_bitstamp_1min_2021.csv.gz`, helpers joints.
