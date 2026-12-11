# D1-1048 — Transpositions disjointes

Précontrôle UTC et deux rejeux identiques. **190 clôtures**, 92 fenêtres disjointes, 136 clôtures TRAIN 2013–16. Deux types de paire chronologique sont absents ou ne surviennent qu’une fois, comme le laissait craindre la rareté horaire.

| Bras sur 1 826 jours | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Transpositions disjointes, global | 53,987 % |
| Durée, global | 54,114 % |
| Éligibilité sans disjonction, global | 53,571 % |
| Transpositions disjointes, aux clôtures | 53,758 % |
| Durée, aux clôtures | 54,080 % |

Global contre TWIN −0,534 point, IC par mois [−1,766 ; +0,729]. Le témoin mèche entraîné sur 2015–16 (résultat secondaire) donne nominalement 55,707 % ; il retombe à 54,563 % sur TRAIN 2013–16 et 54,190 % avec 2012. Il ne valide pas la règle sur corps : auditer ses changements appariés par année et son écart à TWIN avec correction pour ce choix parmi plusieurs bras avant d’en tirer une conclusion. Aucun bras à 60 % et aucun nouveau canon.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/disjoint_permutation_d1_1048.py sortie`. Réserve fermée.
