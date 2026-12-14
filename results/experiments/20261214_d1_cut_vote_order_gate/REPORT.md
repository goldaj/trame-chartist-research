# J+1 — la contiguïté des votes CUT n'aide pas

Sur 1 826 jours, les 24 prévisions horaires passées sont toutes disponibles pour 1 822 jours. L'histogramme qualifie 439 jours et contredit TWIN sur 192. Exiger huit votes majoritaires consécutifs qualifie 209 jours et réduit les contradictions à 96.

| Règle | Précision équilibrée | Réparations / dommages | Plafond sans dommage |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0 / 0 | référence |
| Histogramme | 54,368 % | 94 / 98 | 59,716 % |
| Votes regroupés | 54,105 % | 44 / 52 | 56,978 % |

Delta de l'ordre par rapport à TWIN : −0,415 point, IC95 descriptif par mois UTC [−1,620 ; +0,648] point. Médiane des permutations intra-jour +0,059 point, bande descriptive [−0,560 ; +0,666] : aucun avantage de l'ordre. Les permutations ne fixent pas le nombre de déclenchements ; le contraste mesure la règle complète, pas un effet à couverture fixe. Une règle contrainte au masque histogramme ne peut pas atteindre 60 % même si elle choisit parfaitement les inversions. Ce plafond n'est pas un score.

Précontrôle de clôture UTC passé (3 fixtures). Rejouer depuis la racine des sorties gelées : `python d1_cut_vote_order_gate.py`. Aucune réserve ni valeur individuelle publiée.
