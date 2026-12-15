# H1 · Le résumé quotidien ETH et BTC ne se transfère pas à l’heure suivante

Les [statistiques quotidiennes conjointes testées à J+1](../20261215_d1_ethusd_summary_ablation/REPORT.md) sont projetées sur les mêmes origines BTC horaires, sans entraîner sur le label J+1. Une clôture de minuit n’est utilisée qu’à partir de **01 h UTC**. Les deux lots contiennent 8 759 origines horaires chacun, et **367/366 dates de clôture distinctes** respectivement (incluant l’ultime date de l’année précédente).

| BTC hausse H+1 | 2020 | 2021 |
| --- | ---: | ---: |
| CUT | 56,825 % | 53,813 % |
| BTC quotidien seul | 56,838 % | 53,791 % |
| ETH quotidien seul | 56,951 % | 53,745 % |
| Deux actifs, résumé marginal | 56,745 % | 53,728 % |
| Deux actifs, ETH retardé d’un jour de plus | 56,899 % | 53,712 % |

Le résumé marginal fait **−0,080 puis −0,085 point** face à CUT (IC95 [−0,310 ; +0,157] et [−0,454 ; +0,353]). ETH seul est un peu plus haut en 2020, non reproduit en 2021 et non distinct de CUT (les IC recouvrent zéro). Le résumé à deux actifs répare 72/104 décisions et en dégrade 79/111. Le décalage testé n’est pas une preuve de réception effective ; il distingue un résumé lent d’une bougie instantanée.

Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette graphe H1 épinglé> <pilote aire D1 épinglé> <dossier Bitstamp ETH/USD>`. Aucun accès à la réserve ni export de données par cas.