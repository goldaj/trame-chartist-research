# Recomposition directionnelle BTC depuis le token de largeur

[Protocole](PROTOCOL.md) gelé au commit 3308b710e08ce8ecea12edb0acb4a669e3ee9f30. Deux tables ajustées, 16 rejeux, fixtures PASS et 16 hashes. EXACT via loi totale reproduit COUNT à 1,11e−16 près et mêmes décisions ; aucune utilisation du K effectivement futur pour décider. BA en %.

| Fenêtre | LAST | COUNT | EXACT | K-EXCH | ATTR-GLOBAL | ATTR-OWN | COARSE-ATTR | LAG-ATTR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019–2019 | 51.005 | 51.968 | 51.968 | 51.968 | 51.968 | 51.968 | 50.008 | 50.606 |
| 2020–2021 | 57.362 | 59.011 | 59.011 | 59.011 | 59.011 | 57.849 | 57.558 | 49.383 |

K-EXCH et ATTR-GLOBAL ont exactement les mêmes directions que COUNT sur les deux fenêtres (en 2019 même ATTR-OWN). Récemment ATTR-GLOBAL NLL équilibrée **.678801 vs .689022 COUNT**, mais 59,011 % BA inchangée. En 2019 NLL .703234 vs .693663 (pire). ATTR-OWN 57,849, COARSE-ATTR57,558, LAG-ATTR49,383 % sur2020/21. La recomposition du prochain état monde peut modifier la probabilité sans améliorer la décision BTC ; absence de transport de la NLL. Les priors et marges sont cohérents par construction, le témoin échangeable reste une approximation structurelle pas une loi économique. [Agrégats](metrics.json), [code](run.py), pas réserve ni promotion.
