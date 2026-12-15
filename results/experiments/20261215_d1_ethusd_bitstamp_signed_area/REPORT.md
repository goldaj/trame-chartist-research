# D1 · Le résumé conjoint ETH/BTC est plus prometteur que son aire

Bitstamp, deux couples USD distincts et les mêmes jours UTC, **366 origines en 2020 et 365 en 2021**. Pas de BTC imposé comme dénominateur de l’ETH ni d’ordre supposé à l’intérieur de la bougie. Le témoin à l’ETH déphasé change les trois aires à toutes les origines. Précontrôle minuit et troncature passés.

| BTC hausse J+1 | 2020 | 2021 |
| --- | ---: | ---: |
| TWIN | 56,652 % | 55,698 % |
| Résumé conjoint sans aire | 58,792 % | 57,464 % |
| Aire orientée | 58,424 % | 57,451 % |
| Aire non signée | 57,870 % | 55,190 % |
| Aire déphasée | 58,042 % | 56,381 % |

Le résumé simple est **+2,140 et +1,767 point** au-dessus de TWIN en estimation centrale, mais les IC95 appariés recouvrent zéro sur chacune des années ([−1,015 ; +5,781] et [−1,998 ; +5,054]). L’aire n’améliore pas ce résumé. Elle corrige 40 et 32 décisions TWIN, en dégrade 43 et 26 ; l’écart à son témoin déphasé n’est séparé de zéro ni en 2020 ni en 2021. L’intérêt est donc de vérifier d’abord le résumé de deux actifs de même cotation hors de cette période avant de complexifier l’alphabet.

Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette D1 épinglé> <pilote aire H1 épinglé> <dossier Bitstamp ETH/USD>`. Aucune réserve ni export individuel ; résultats exploratoires.