# GRAM : repartir d'un état commun sans deviner le passé

Quand les complétions possibles d'un trou rejoignent le même début de fragment, la même somme et le même seuil, le découpage peut recommencer avec un marqueur de discontinuité. La partie passée demeure incertaine ; une reprise n'est pas une reconstruction.

| Taille du trou | Flux testés | État commun retrouvé | Nouveaux tokens certifiés au-delà du préfixe commun | Tokens faux avec un redémarrage naïf |
|---|---:|---:|---:|---:|
| Un symbole | 10 240 | 3 900 | 1 120 sur 960 flux | 9 760 / 14 688 |
| Deux symboles | 9 216 | 1 372 | 312 sur 280 flux | 7 448 / 11 528 |

Aucun des 2 592 tokens émis par resynchronisation ne diverge du vrai rejeu aux mêmes dates. La coupure n'est pas anodine : les états se rejoignent alors que l'historique reste ambigu sur 2 172 flux avec un trou et 1 300 avec deux. Le témoin se réinitialise au premier symbole après le trou ; un token est faux si son triplet (début, fin, signe) ne correspond à aucun token du rejeu exact.

Reproduction : `node fixture.cjs`. Grammaire et délais synthétiques uniquement. L’étape pratique exige un flux qui garantit l’identité et la clôture du trou ; sur un vrai marché, ne pas assimiler absence de transactions à perte de messages. Aucun score H+1/J+1.
