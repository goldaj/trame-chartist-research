# Une orientation stable aux amorces peut rester statistiquement incertaine

[Protocole avant fit](PROTOCOL.md) · [Code](runner.js) · [Métriques](metrics.json). Six fenêtres avec mêmes supports TRAIN/TEST que le lot pile J+1 (t≥15). Quatre témoins et trois règles de stabilité. 42 bras/replays de décision, sept sous-fits d'amorces par fenêtre et sous-fits annuels dans ERA distincts ; ce ne sont pas 42 grammaires nouvelles. Deux replays exacts ; fixtures nulle et déterministe et contrôle chronologique passés. Données Bitstamp 2012–21 seulement.

| Fenêtre | Amorces accordées /7 | LAST | PERSIST | REVERSE | CONSTANT | PREFIX | ERA | BLOCK-GATE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 7 | 44,059 | 44,059 | 55,941 | 50,000 | 44,059 | 55,941 | 50,000 |
| 2016 | 4 | 53,068 | 46,932 | 53,068 | 50,000 | 50,000 | 53,068 | 50,000 |
| 2017 | 5 | 46,597 | 53,403 | 46,597 | 50,000 | 50,000 | 46,597 | 50,000 |
| 2018 | 6 | 44,368 | 44,368 | 55,632 | 50,000 | 50,000 | 55,632 | 50,000 |
| 2019 | 7 | 51,005 | 48,995 | 51,005 | 50,000 | 51,005 | 51,005 | 50,000 |
| 2020–21 | 7 | 57,362 | 42,638 | 57,362 | 50,000 | 57,362 | 57,362 | 50,000 |

BA en %. Les six intervalles bootstrap TRAIN pour la différence conditionnelle de classes traversent zéro. Même lorsque les sept amorces concordent (2015, 2019, 2020/21), le signe moyen reste statistiquement incertain sous ce rééchantillonnage. BLOCK-GATE n'active donc aucun état directionnel et rend 50 % sur les six fenêtres, en prédisant toujours la classe majoritaire TRAIN. Ce n'est pas une abstention, ni une amélioration réelle. PREFIX tombe vers CONSTANT dans trois fenêtres (2016,17,18), ne détecte pas l'orientation erronée 2015 malgré l'accord des 7.
 
ERA reproduit exactement REVERSE sur les six fenêtres. Ainsi ses deux gains contre LAST (2015, 2018, +11,882 et +11,264 pp, bornes +3,163 et +5,293) ne constituent pas une découverte : le témoin REVERSE fixe, prévu au protocole, fait exactement la même chose. Il est inférieur à 50 % en 2017 ; impossible d'attribuer le gain à une meilleure distinction des régimes. Sur 2020/21 LAST, REVERSE, PREFIX et ERA font tous 57,362 %, aucune différence de décision, BLOCK-GATE 50 %.

**Conclusion :** la stabilité aux perturbations de support TRAIN et l'incertitude d'échantillonnage ne mesurent pas la même chose. Le test d'incertitude évite une orientation fragile mais ne révèle pas une orientation utile ; à J+1 le signal appris est faible relativement à sa variabilité, même sur plusieurs années de TRAIN. Conserver les deux tests comme qualification des futurs candidats, ne pas promouvoir la constante, ne pas ajuster la largeur des blocs ou le nombre d'amorces à la performance du lot. TWIN historique non apparié, aucun 60% confirmé, réserve 2022–26 intacte.
