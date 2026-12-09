# H1-840 · LADDERCAPACITY

**Élargir le réseau et l'entraîner plus longtemps ne fait pas mieux que CUT à découpage identique.** ALTLADDER [H1-838](../20261209_s3r_exotic_altladder/REPORT.md) et ses **25 919 frontières** à la minute sont gelés. L’une des longueurs est redondante avec le sens et l’autre longueur sur exactement toutes les fermetures TRAIN et MONITOR (tolérance 10⁻¹²). Les non-linéarités voient uniquement l’heure de fermeture, le leader et la longueur croissante. Les fragments ouverts restent sur CUT.

| Variante | BA TRAIN court | BA TRAIN long |
|---|---:|---:|
| CUT | 55,714 % | 55,714 % |
| Ridge complet | 55,673 % | 55,707 % |
| Ridge sans redondance | 55,673 % | 55,707 % |
| 8 neurones, 12 passes | 55,631 % | 55,698 % |
| 8 neurones, 80 passes | 55,631 % | 55,707 % |
| 48 neurones, 12 passes | 55,630 % | 55,699 % |
| 48 neurones, 80 passes | 55,641 % | 55,708 % |

BA équilibrée sur 43 800 origines 2017–21 ; mêmes données TRAIN 2013–16 et 2015–16 qu’avant. Moyenne de deux graines par ligne. Le principal change **205 décisions**, **−0,007 point** contre CUT (IC apparié par mois 95 % [−0,069 ; +0,058] sur le support minute). Les deux Ridge donnent exactement les mêmes décisions à chaque origine, bien que leurs probabilités diffèrent légèrement sous la même pénalité. La perte d’entraînement baisse de 0,249935 à 0,249933 pour le 48 neurones TRAIN long. C’est une borne expérimentale sur un token de trois champs et un faible budget, pas une preuve générale que les grands modèles ne servent pas. Hors de ce token, rechercher d’abord de nouvelles observations ou des découpages différents plutôt que d’augmenter encore la capacité sur ce seul lot.

Deux répliques identiques des métriques et sorties privées, environ 17,5 s mur chacune et 17,5 s CPU user+système, données et calcul compris, un thread et aucun GPU. Aucun ordre ni accès réserve. [Protocole](PROTOCOL.md), [code](../../../research/token_grammar/laddercapacity_h1_840.py), [agrégats et Brier](metrics.json). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/laddercapacity_h1_840.py <sortie>`.
