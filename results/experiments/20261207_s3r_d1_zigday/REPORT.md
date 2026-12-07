# D1-332 ZIGDAY — les règles s’appliquent aux formes inédites, sans gain de direction

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/zigday_d1.py) · [Agrégats](metrics.json) · [Contraste H1](../20261207_s3r_exotic_surfacetransfer/REPORT.md)

Les zigzags définis sur trois sous-fragments de deux heures sont retirés de l'entraînement des correcteurs, pas du test. Le type lit au contraire l'excursion de chacune des six heures. 1 826 origines, 1 492 ajustées et 1 154 parmi celles-ci avec au moins une des formes exclues. Dans ce sous-groupe, **100 % des transitions** rencontrent le dictionnaire de types contre **33,54 %** de transitions de surface. TWIN n'est pas réentraîné sans les zigzags, et le sous-groupe n'est pas un test chronologique indépendant.

| Bras | Toutes origines | Formes exclues |
|---|---:|---:|
| TWIN | 54,521 % | 53,993 % |
| Type orienté | 53,350 % | 52,383 % |
| Type non orienté | 53,231 % | 52,079 % |
| Surface exacte | 53,588 % | 53,472 % |

Face à TWIN : −1,170 point (IC95 mensuel [−2,611 ; +0,333]), 84 réparations et 110 dégradations ; 0,994209 bit/origine contre 0,993464 pour TWIN. La couverture lexicale transférable ne se traduit pas par une amélioration directionnelle, et l'écart de +0,119 point face à l'ordre détruit n'est pas établi. Le même résultat qualitatif apparaît à H1 mais les observations ne sont pas indépendantes.

Bitstamp 2017–21, deux répétitions exactes, 20 jours d'embargo, 90 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), aucune réserve. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/zigday_d1.py daily332/a`.
