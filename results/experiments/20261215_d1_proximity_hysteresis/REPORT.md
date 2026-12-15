# J+1 : sortir davantage avant le retour élimine trois mots, sans gain robuste

Minuit vérifié, 1 826 origines communes, ancien bras reproduit. Exiger une sortie de 5 pb avant la clôture dans ±1 pb laisse 207 épisodes sur les 210 du seuil de sortie à 1 pb. Le mot strict ne s’active jamais seul.

| Bras | BA |
|---|---:|
| TWIN | 54,521 % |
| OHLC | 54,410 % |
| Sortie 1 pb, retour 1 pb | 54,555 % |
| Sortie 5 pb, retour 1 pb | 54,707 % |
| Deux seuils après rotation | 54,003 % |

Le vrai découpage fait 80 réparations pour 76 dégâts, +0,187 point vs TWIN, IC95 [−1,070 ; +1,434]. Son Brier 0,247643 est inférieur à TWIN (0,247736) mais légèrement supérieur au seuil simple (0,247637). Le modèle est réajusté sur les valeurs du mot fixées par le protocole ; trois différences structurelles ne signifient donc pas trois changements de décision. Aucun signal confirmé ; réserve fermée.
