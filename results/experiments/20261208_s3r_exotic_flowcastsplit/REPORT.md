# H1-705 FLOWCASTSPLIT — le flux selon le nombre et la taille moyenne des transactions

**Petit avantage nominal, pas établi.** Quand le nombre est au-dessus de sa médiane passée mais la taille moyenne sous la sienne, lire le flux séparément du cas inverse. La règle change 779 décisions face à CUT, 396 corrections et 383 dégradations. L'écart apparié avec CUT reste compatible avec zéro.

| Variante | Sur les mêmes 36 611 heures | Sur les 43 800 origines |
|---|---:|---:|
| CUT | 56,143 % | 55,714 % |
| Marges seules | 56,124 % | 55,699 % |
| Taille seule | 56,117 % | 55,692 % |
| Tags décalés | 56,022 % | 55,616 % |
| Taille × nombre | 56,179 % | 55,745 % |

37 644 origines couvertes et 36 611 ajustées, repli CUT ailleurs. Sur le support apparié : +0,036 point contre CUT, IC mensuel 95 % [−0,117 ; +0,207] ; +0,062 contre taille seule [−0,054 ; +0,183] ; +0,156 contre témoins décalés [−0,008 ; +0,315]. Comptes 79 738 petits/actifs et 87 320 grands/calmes ; observations recouvrantes, pas des événements indépendants. Brier apparié 0,245130 vs CUT 0,245160, mais les marges seules donnent 0,245127. Le dénominateur est le nombre agrégé de transactions de l'heure ; aucune taille individuelle ni identité des opérateurs n'est inférée.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/flowcastsplit_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.flowcastsplit_h1 sortie`. Cinquante-trois ZIP vérifiés, médianes excluant la bougie courante, labels de dialecte exclusifs et témoins à mêmes comptes pour la rotation. Deux replays exacts (2,51 et 2,69 s). Pas de réserve 2022–26, d'ordre ou de rentabilité.