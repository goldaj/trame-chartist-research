# H1-416 AMBIGUT — deux lectures concurrentes ne battent pas CUT

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/ambigut_h1.py) · [Agrégats](metrics.json)

L'analyse d'un mot déjà entièrement observable accepte la première et la dernière limite résiduelle entre 4 et 8 h. Les cas où les deux limites diffèrent sont **10 355 sur 43 056** ajustés (24,0 %). On moyenne les deux décodeurs Ridge sans apprendre de poids. Le témoin à frontières transportées conserve presque exactement leur histogramme, sans synchroniser la frontière avec les rendements actuels.

| Bras | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Première limite | 55,642 % |
| Dernière limite | 55,625 % |
| Moyenne des deux | 55,627 % |
| Deux coupes fixes | 55,602 % |
| Deux coupes transportées d'une semaine | 55,653 % |

Face à CUT : −0,088 point (IC95 mensuel [−0,168 ; −0,005]), 112 décisions réparées et 151 dégradées. Sur les cas à double limite, moyenne **54,808 %** contre **54,834 %** CUT, descriptif seulement. Perte logarithmique : 0,987372 bit/origine contre 0,987349 pour CUT. L'ambiguïté n'apporte pas de gain dans cette famille ; pas de recherche de pondération rétrospective.

Même cohorte Bitstamp 2017–21 (43 800 origines), contrôles coupe unique/multiple/défaut, de causalité et d'échelle ; deux répétitions exactes, 20 h embargo, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207) et réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/ambigut_h1.py exotic416/a`.
