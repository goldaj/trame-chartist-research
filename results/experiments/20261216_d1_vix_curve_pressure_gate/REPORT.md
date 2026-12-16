# J+1 — Le filtre externe VIX ne réplique pas un avantage

| Direction équilibrée BTC | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Pression sans filtre | 60,260 % | 51,417 % |
| Pression en inversion VIX/VIX3M | 57,962 % | 55,698 % |
| Témoin à cinq séances de retard | 57,811 % | 55,698 % |

Le filtre était actif 74 jours en 2020 (7 réparations, 4 nouvelles erreurs) et seulement deux jours en 2021, sans bascule de direction. Le témoin avait les mêmes nombres de jours admissibles. L’écart direction vs TWIN en 2020 reste incertain, +1,310 point [−0,682 ; +4,314]. Le Brier 2020 s’améliore face à TWIN [gain 0,000053 ; 0,005253], mais la variante agit comme TWIN l’année suivante et ne réplique pas ce gain. Fin du test, aucun nouveau seuil d’inversion ajusté. Le 60,260 % reproduit ici est le même candidat et le même lot déjà signalés, non un nouveau franchissement.

Cohorte complète, une marge d’une journée calendrier supplémentaire après la clôture du VIX, sans réception historique certifiée. VIXCLS et VXVCLS épinglés par empreinte sur le cache historique borné du volet WORLD ; séries officielles [VIXCLS](https://fred.stlouisfed.org/series/VIXCLS) et [VXVCLS](https://fred.stlouisfed.org/series/VXVCLS). Précontrôle D1 UTC passé. Rejeu `PYTHONPATH=. python check.py pression.py dossier_vix parent.py loader.py`. Aucune réserve ni données individuelles.
