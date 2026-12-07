# H1-417 COLLIDEFIX — séparer un symbole quand deux périodes concordent

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/collidefix_h1.py) · [Agrégats](metrics.json)

Deux chemins de même symbole à quatre signes peuvent atteindre maximum et minimum dans un ordre contraire. L'éclatement n'est utilisé que si le résidu de CUT entre les deux branches diffère suffisamment et dans le même sens dans deux parties chronologiques de TRAIN. L'éclatement qualifie 0 à 6 états par pli (0 à 9 pour le bit décalé), soit 7 108 origines ajustées sur 43 056. La fixture rejette l'éclatement quand les deux parties de TRAIN se contredisent.

| Bras | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Éclatement partout | 55,614 % |
| Éclatement filtré | 55,558 % |
| Symbole inchangé | 55,546 % |
| Bit transporté d'une semaine, filtré | 55,431 % |

Filtré moins CUT : −0,156 point (IC95 mensuel [−0,348 ; +0,034]), 963 réparations et 995 dégradations. Face au bit ancien, +0,127 point (IC [+0,013 ; +0,243]), mais aucun avantage attribuable au filtrage face à l'éclatement universel (−0,056 point, IC [−0,203 ; +0,100]). La perte logarithmique passe de 0,987349 à 0,987264 bit/origine ; ce faible écart descriptif ne confirme ni calibration ni progrès directionnel.

43 800 origines Bitstamp 2017–21 ; 20 h embargo, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), deux répétitions exactes. Pas de réglage des seuils ni réserve ouverte. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/collidefix_h1.py exotic417/a`.
