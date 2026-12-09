# H1-931 · FLOWVETO
Le corps moyen peut pencher d’un côté et sa moyenne pondérée par le volume de l’autre. On ne coupe que si l’opposition survit au retrait de la bougie qui contribue le plus au vote pondéré. Ce volume de bougie ne distingue pas des ordres acheteurs et vendeurs. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/flowveto_h1_931.py) · [Agrégats](metrics.json).

Sur **43 800 origines** : **7 342 fermetures M1** (14 min en médiane). **55,750 %** en entraînement long, **55,748 %** en court, **55,714 % CUT**. Écart du principal **+0,036 point** (IC par mois **−0,031 à +0,104**), 151 décisions modifiées. L’écart n’est pas établi. Le témoin sans retrait donne 55,675 % sur 22 341 fermetures ; avec le volume décalé d’une bougie, 55,690 % sur 6 724 fermetures.
M5 longue : 55,705 %, 225 fermetures ; seulement 53 heures de double fermeture. Cette variante traite des bougies agrégées plus longtemps et n’est pas un second jeu indépendant.

De 1 439 fermetures TRAIN court à 2 833 long, CUT inchangé en l’absence du motif. Vérifications de l’échelle de volume, de l’absence de conflit à volume constant et de l’invariance sous ajout après fermeture. Deux replays CPU finaux identiques ; aucun fichier individuel publié, réserve 2022–26 fermée.
