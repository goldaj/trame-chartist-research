# GRAM — Le budget ne fixe pas quels cas on corrige

Sur 25 couples de changements d'échelle strictement positifs, le tri global par distance brute change sa sélection à budget fixe dans **20/25** : un remplacement sur quatre dans 11 cas, deux dans 9 cas. Les décisions de référence et l'ordre à l'intérieur de chaque pli sont pourtant inchangés. Le classement par rang intra-pli ne change jamais sur ce test (0/25).

Cela isole un motif de non-transfert de la porte « confiance » distinct d'un changement du seuil ou de la classe. Un correctif testable serait d'exprimer la distance en rang face à des prévisions historiques déjà disponibles, par sens, avec l'identité ou l'âge de l'étalonnage encodés et un témoin de même quota. Le rang de **tout** le pli utilisé ici n'est pas calculable en temps réel ; l'utiliser en backtest introduirait de l'information future. Aucun résultat BTC ni garantie que ces rangs classent mieux les erreurs.

[Protocole](PROTOCOL.md) · Reproduire : `python run.py` (bibliothèque standard, fractions exactes).