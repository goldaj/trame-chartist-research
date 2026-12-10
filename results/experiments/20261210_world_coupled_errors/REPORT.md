# WORLD — les blocs ratent-ils ensemble ?

On compare l'exactitude du symbole marginal classé premier à sa propre probabilité annoncée, avant de regarder si deux blocs surestiment ou sous-estiment leur performance ensemble. Pas de modification du décodeur.

| Paire | Covariance simultanée H+1 | Témoin décalé d'une heure | Mois positifs |
|---|---:|---:|---:|
| BTC/USD × ETH/BTC | +0,00325 | −0,00193 | 6/9 |
| BTC/USD × PAXG/USDT | +0,00386 | −0,00127 | 8/9 |
| ETH/BTC × PAXG/USDT | +0,00017 | +0,00013 | 5/9 |

À H+1, la dépendance résiduelle la plus régulière concerne BTC et or. Mais les deux symboles premiers sont conjointement exacts **7,18 %** du temps, sous les **7,71 %** attendus par produit de leurs masses : une covariance positive des résidus ne supprime pas l'erreur de calibration. À J+1, le témoin décalé est au-dessus de la covariance simultanée pour les deux paires contenant BTC ; aucun signe stable ne justifie de partager un même coefficient entre horizons.

6 599 heures et 274 jours appariés, 9 mois, pas une preuve indépendante ni un gain de prévision. Étape possible : apprendre sur un TRAIN antérieur une dépendance BTC/or qui préserve les masses marginales, la comparer à un témoin désynchronisé puis évaluer sur une autre période que celle qui a suggéré la paire. On ne choisit pas le coefficient à partir de ces chiffres.

Empreintes et métriques agrégées ci-jointes, réserve fermée, deux exécutions identiques.
