# D1-625 CONTINUATIONFILTER — filtre entraîné sur le prochain corps horaire

**Les mèches n'améliorent ni la tâche auxiliaire ni la direction du jour suivant face aux bons témoins.** Sur 6 824 corps horaires, l'erreur quadratique est légèrement plus faible sans mèches. L'exactitude au seuil ternaire de ±0,33 est identique pour les trois variantes. Sur J+1, neuf directions seulement diffèrent entre filtres appris avec et sans mèche.

| Variante | MSE du prochain corps H1 | Exactitude symbole H1 | BTC J+1 équilibrée |
|---|---:|---:|---:|
| TWIN | — | — | 54,521 % |
| Marges seules | — | — | 53,597 % |
| Trois corps | 0,875666 | 11,694 % | 53,826 % |
| Ordre tourné en lecture | 0,881363 | 11,694 % | 53,801 % |
| Trois corps et mèches | 0,876611 | 11,694 % | 53,877 % |

1 826 jours communs, 1 706 ajustés. Écart vs TWIN −0,644 point, IC mensuel 95 % [−2,053 ; +0,810] ; vs corps seuls +0,051 [−0,287 ; +0,391]. Une correction par résidu modifie 186 décisions face à TWIN (88 corrections, 98 dégradations). Apprendre un filtre de continuation n'est pas entraîner un grand réseau. Le filtre voit uniquement les trois H1 précédant chaque cible auxiliaire ; pour la cible quotidienne, ses erreurs sont désormais observées au moment de la décision. Les quatre cibles auxiliaires d'un jour ne sont pas quatre cibles quotidiennes. L'égalité de l'exactitude auxiliaire à ce seuil ne valide aucune de ces variantes.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/continuationfilter_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.continuationfilter_d1 sortie`. Vérifié : indices causaux, suffixes exclus de l'apprentissage du filtre, mutation hors pli sans effet sur le filtre, et fixture directionnelle. Deux replays exacts (0,64 et 0,56 s), JSON et prédictions privées. Aucune réserve 2022–26, ordres, rentabilité ou série par cas publique.