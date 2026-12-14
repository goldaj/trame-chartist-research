# H1 · Attendre deux réparations n’améliore pas la candidate figée

Sur **8 760 heures** de 2021, la bascule causale gagne 27 réparations et ajoute 19 erreurs : **53,897 %**, contre **53,807 %** pour CUT. L’intervalle d’écart [−0,037 ; +0,217] point inclut zéro, et sans bascule la candidate figée est numériquement meilleure (**54,044 %**, 88/67 répliqués). Ajouter 24 heures à la disponibilité des résultats donne **53,864 %**, 26/21. Les deux routeurs choisissent la candidate sur 2 992 heures, mais ne retouchent que 46 ou 47 décisions. Compter la couverture comme un nombre d’erreurs corrigées serait trompeur.

On n’admet que les résultats dont l’instant cible est strictement antérieur à l'origine de décision, délai supplémentaire compris. Quatre mutations de labels encore inconnus laissent les préfixes inchangés. Cette même candidate avait échoué au transfert vers 2017–19 ; le test 2021 ne renverse pas ce constat et n'est pas une confirmation indépendante. Pas de réserve ni promotion.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
