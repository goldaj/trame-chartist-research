# J+1 · GLD : le mouvement BTC après l'ancre américaine ne confirme pas le lendemain

L'idée était qu'après une divergence entre l'ETF or et le BTC, un début de retour du BTC dans le sens de GLD annonce une poursuite le lendemain UTC. Ce filtre se déclenche sur **61 puis 54** jours ; il ne donne pas de gain répliqué. Le test porte sur le BTC de la prochaine clôture UTC, pas sur GLD.

| Précision équilibrée, repli TWIN hors signal | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | **56,70 %** | 55,84 % |
| Signe GLD seul | 48,29 % | 48,14 % |
| Signe du BTC après l'ancre seul | 50,09 % | 51,43 % |
| Divergence GLD/BTC seule | 52,62 % | 55,03 % |
| Divergence puis BTC dans le sens de GLD | 53,39 % | **56,10 %** |
| Divergence persistante après l'ancre | 55,93 % | 54,78 % |

Le filtre « retour dans le sens GLD » répare 13 erreurs dans chacune des années, mais en crée 24 puis 12. Le gain 2021 de **+0,26 point** est incertain (IC95 % mensuel −2,30 à +2,76) après une baisse de 3,30 points en 2020. Brier légèrement pire que TWIN aux deux dates. Ne pas inverser après coup le signe des bras ayant perdu.

Sur 253 puis 251 jours avec deux séances GLD rapprochées et trois points BTC disponibles, les ancres utilisent 16 h New York (heure d'été vérifiée) et la dernière clôture BTC est une heure avant la prévision. L'ancre n'est pas une affirmation de l'instant exact d'une clôture GLD écourtée ou de la mise à disposition de l'archive. Aucune valeur future utilisée dans les entrées, aucune période réservée ni prix publié. Rejeu `python check.py <racine archive Bitstamp> <TWIN> <lecteur H1> <duels D1> <archive GLD>` ; [protocole](PROTOCOL.md) · [métriques](metrics.json).