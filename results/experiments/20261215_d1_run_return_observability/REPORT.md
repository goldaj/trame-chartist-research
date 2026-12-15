# J+1 : un retour quasi observé n’est pas un croisement interpolé

Sur 1 826 jours, le parcours cumulé open–close traverse ou atteint zéro 1 447 fois, mais une clôture horaire revient dans ±1 pb après une sortie dans seulement 210 cas. 1 243 sont continus seulement et six dans la bande seulement. Le bras continu reproduit exactement le résultat antérieur ; minuit et fixtures vérifiés.

| Bras | BA |
|---|---:|
| TWIN | 54,521 % |
| OHLC | 54,410 % |
| Retour continu | 54,080 % |
| Retour quasi observé | 54,555 % |
| Retour quasi observé tourné | 53,774 % |

Le vrai découpage fait **78 réparations / 77 dégâts**. Écart vs TWIN +0,034 point, IC95 [−1,179 ; +1,243] ; Brier 0,247637 contre 0,247736. La définition d’observabilité change bien le mot, pas suffisamment la prévision pour conclure. Réserve fermée ; pas de promotion.
