# WORLD · 3 092 clôtures GVZ retrouvées, pas de signal directionnel net pour GLD

L’[archive quotidienne Cboe](https://www.cboe.com/tradable-products/vix/vix-historical-data) fournit **3 092 valeurs GVZ avant 2022**, du 18 septembre 2009 au 31 décembre 2021. Cette archive d’indice n’est pas un historique de premières diffusions. Dans le test, le ratio implicite/réalisé est calculé avec un retard de deux séances GLD et comparé à trois séances, sur des dates exactement communes ; on ne revendique pas de chronologie de réception observée. Le VIX d’actions, distinct du GVZ d’or, sert de témoin.

| Prochaine clôture GLD | Prix seul | GVZ niveau et variation | GVZ / réalisé | VIX / réalisé | GVZ / réalisé, une séance de plus |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2020, 250 séances | 43,203 % | 44,648 % | 45,628 % | 47,185 % | 45,661 % |
| 2021, 252 séances | 50,400 % | 48,863 % | 50,806 % | 50,025 % | 50,019 % |

Pour l’écart d’or contre prix seul, les IC95 appariés par mois recouvrent zéro dans les deux lots : [−3,242 ; +8,336] et [−0,834 ; +1,662] points. La coupe 2021 n'ajoute qu’une correction nette (3 réparations et 2 dégradations). Le témoin VIX est meilleur sur 2020, mais reste en dessous de 50 % et son avantage sur le prix seul ne se reproduit pas en 2021. Aucune preuve que l’écart propre à l’or aide à prévoir la direction de GLD ; le test ne mesure pas s’il prédit l’amplitude ou la direction du BTC.

Rejouer `python fetch.py <cache GVZ>`, puis `python check.py <cache GVZ> <cache VIX> <cache GLD>` avec les empreintes épinglées. Seulement métriques agrégées, ni cours, ni réserve.