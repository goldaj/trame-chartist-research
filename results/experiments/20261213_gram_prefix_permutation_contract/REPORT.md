# GRAM · Un témoin désordonné ne peut pas conserver tous les préfixes

Sur **81 suites synthétiques de quatre phrases** alternées, le zigzag réel et la rotation circulaire ferment chacun six fois, mais leurs instants ou présences de coupe diffèrent dans **9 suites**. Pour **3 préfixes sur 27**, changer seulement la quatrième phrase suffit à créer ou supprimer une coupe que le témoin circulaire date de la troisième. Ce témoin conserve le nombre global de coupes, pas les événements ni leur disponibilité. S’il est calculé à la clôture du jour, ce décalage n’est **pas** une fuite pour la cible J+1 ; ne pas interpréter sa coupe affichée comme une détection intra-journalière utilisable.

| Témoin | Coupes à la fin | Coupes effectivement émises au troisième instant |
|---|---:|---:|
| Horloge réelle | 6 | 3 |
| Rotation circulaire | 6 | non causale à cet instant |
| Retard sans remplissage | 3 | 0 |
| Paires tamponnées puis inversées | 6 | 0 |

Le tampon conserve l’histogramme total et retarde les 3 coupes qu’il place au troisième symbole jusqu’à la quatrième arrivée. Si un témoin émet exactement un symbole par arrivée et conserve le multiensemble de **chaque** préfixe, la différence de compte entre les préfixes de longueur n et n−1 impose que son n-ième symbole égale celui de la source. Il faut donc relâcher la cadence, l’égalité de chaque préfixe, ou mesurer le témoin à la clôture commune. Pour isoler le contenu sans perturber un découpage, préférer le [témoin retardé à frontières strictement identiques](../20261213_valid_zigzag_matched_friction/REPORT.md). Pour isoler le découpage à la même échéance, facturer la latence et mesurer la couverture sur des origines identiques.

Démonstration et fixture exhaustive ; aucun marché, score BTC ou fit. [Protocole](PROTOCOL.md) · [Code](replay.mjs) · [Agrégats](metrics.json).
