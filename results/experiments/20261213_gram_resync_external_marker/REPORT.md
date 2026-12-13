# GRAM · Une balise externe réinitialise sans être imitée par le bruit

[Protocole avant test](PROTOCOL.md) · [Code](check.py). **6 561 mots × 9 phases**, 944 784 comparaisons de préfixe. Fréquence brute appariée : 45 927 balises sur flux propre pour les trois bras balisés. La ponctuation interne 22 monte à 78 732 après insertion, contre 45 927 pour l'horloge externe.

| Bras | Positions en désaccord sur 354 294 | Dès une balise propre | États différents à la balise |
|---|---:|---:|---:|
| Adaptatif sans balise | 8 208 (2,32 %) | — | — |
| Interne 22 avec reset | 23 076 (6,51 %) | 0 / 74 763 | 0 / 22 761 |
| Externe avec reset | **6 681 (1,89 %)** | **0 / 98 415** | **0 / 32 805** |
| Externe avec cause seule, sans reset | 7 296 (2,06 %) | 249 / 98 415 | 773 / 32 805 |

Peindre la même frontière ne resynchronise pas forcément le parseur : sans remise à zéro, des états restent différents, et certains donnent des frontières divergentes plus tard. Le reset externe réduit aussi les écarts globaux face au parseur sans marqueur dans cette perturbation. Les effectifs après balise interne et externe diffèrent : le même nombre total de balises ne garantit pas la même couverture (22 se groupe). Cela suppose un canal horaire externe fiable, sans rattachement rétroactif ; les coupures totales diffèrent encore. Prochain comparatif possible : jitter/perte de la balise et couverture fixe, plutôt que supposer une horloge parfaite. Aucun marché, fit ni prévision.
