# H1-409 ORDERLOOM — ordres conjoints rendement/volume

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/orderloom_h1.py) · [Agrégats](metrics.json)

Les signes des différences de rendement et de volume forment une table de contingence, séparée en comparaisons entre bougies adjacentes et entre bougies éloignées. Les fréquences conjointes sont centrées sur les marges, sinon un jet signé peut se réduire aux marges. La fixture retrouve des chemins à marges égales et associations différentes ; l'ordre ne change pas avec l'échelle ou le futur. Les égalités représentent moins de 0,007 % dans toutes les bandes et variantes.

Sur 43 800 origines, 43 056 ajustables : **55,630 %** pour les associations, **55,611 %** marges seules, **55,638 %** avec volumes des associations retardés d'une semaine, **55,714 % CUT**. Face aux marges : +0,019 point (IC95 mensuel [−0,023 ; +0,061]), pas mieux que le témoin. Face à CUT : −0,084 point [−0,178 ; +0,016], 216 décisions réparées et 253 dégradées. Brier 0,245618 contre 0,245642 ; ce faible écart descriptif ne confirme pas une amélioration directionnelle.

Bitstamp 2017–2021, empreintes dans les agrégats, seed bootstrap 20261207 et 2 000 rééchantillonnages mensuels, embargo 20 h, 720 TRAIN minimum. Deux répétitions identiques, réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/orderloom_h1.py exotic409/a`. Pas de recherche de retards après lecture des résultats.
