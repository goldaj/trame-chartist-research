# H1-698 BACKQUOTE — références arrière typées

**Pas de nouveau repère.** La grammaire des références arrière améliore de +0,067 point les marges seules, mais atteint 55,659 % contre 55,714 % pour CUT. Le témoin circulaire obtient 55,643 % : l'avantage du vrai voisinage n'est pas établi.

| Variante | Exactitude équilibrée | Brier | Corrections / dégradations (vs CUT) |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges seules | 55,592 % | 0,245573 | 411 / 466 |
| Pointeur non typé | 55,604 % | 0,245576 | 413 / 463 |
| Pointeur à contexte permuté | 55,643 % | 0,245577 | 430 / 463 |
| Pointeur typé | 55,659 % | 0,245570 | 432 / 458 |

43 800 origines, 43 056 ajustées. Sur celles-ci, le recodage change tous les vecteurs face aux deux témoins. Delta contre CUT −0,055 point, IC mensuel 95 % [−0,185 ; +0,079] point ; contre marges +0,067, IC [+0,012 ; +0,122], borne inférieure corrigée +0,005. Contre contexte permuté +0,016, IC [−0,051 ; +0,080]. Brier légèrement meilleur, valeur descriptive sans test confirmatoire. Ce sont des effets du résumé et du décodeur, non une mesure de compression ou d'exactitude du prochain symbole.

[Protocole préalable](PROTOCOL.md), [métriques](metrics.json), [code](../../../research/token_grammar/backquote_h1.py). Python 3.12.16 / NumPy 2.3.5 (CPU un thread). Commande depuis la racine, avec corpus historique et repère épinglés : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.backquote_h1 sortie`. Deux sorties JSON et archives privées identiques octet pour octet, 9,25 et 8,43 s, tests de séparation, préfixes immuables et mutation future passés. La rotation est uniquement un témoin historique interne à une fenêtre close. Pas de nouvel essai sur la période 2022–26, pas de conclusion de rentabilité.