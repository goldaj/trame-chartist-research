# D1-337 NESTEDDAY — une règle quotidienne ouvre le parseur horaire

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/nestedday_d1.py) · [Agrégats](metrics.json) · [Volet horaire](../20261207_s3r_exotic_nestedchild/REPORT.md)

Les quatre rendements quotidiens sont clôturés avant l'ouverture du jour observé. Si le dernier contredit le cumul antérieur, il active une sous-lecture horaire jusqu'à deux heures avant l'origine de la prévision J+1. Aucun token n'est antidaté. 869 activations réelles sur 1 706 ajustables (867 pour le témoin décalé), dernier fragment clos moyen de 3,70 h.

| Bras sur 1 826 origines | Précision directionnelle équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Enfant fixe, parent réel | 52,817 % |
| Enfant adaptatif, parent retardé | 52,698 % |
| Enfant adaptatif, parent réel | 52,648 % |
| Enfant adaptatif partout | 52,368 % |
| Parent seul | 52,283 % |

L'emboîtement améliore descriptivement le parent seul (+0,365 point, IC95 mensuel [−0,834 ; +1,704]), pas le témoin décalé ni le repère. Face à TWIN : −1,873 point (IC [−3,617 ; −0,048]), 95 décisions réparées et 129 dégradées. Perte logarithmique : 0,995184 bit/origine contre 0,993464 pour TWIN. Aucun poids ni frontière à réajuster sur ce lot.

Bitstamp 2017–21, deux répétitions exactes ; 20 jours d'embargo et 90 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), aucune réserve. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/nestedday_d1.py daily337/a`.
