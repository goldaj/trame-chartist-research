# D1 : séparer le facteur ETH n’améliore pas la prédiction BTC

Sur les mêmes **148 jours** d’août–décembre 2021, TWIN **57,416 %**. Les cinq modèles ont tous appris sur les mêmes **175 dates** BTC. Le bêta simultané BTC sur ETH, appris sans les cibles de direction en TRAIN, vaut **0,644**, et explique 67,46 % de la variance horaire BTC dans TRAIN. C'est une association de rendements horaires, pas une preuve de capacité à prévoir le lendemain.

| Entrée du décodeur | Précision équilibrée | Brier | Réparations / dommages vs TWIN |
|---|---:|---:|---:|
| BTC seul | 56,027 % | 0,24894 | 28 / 30 |
| ETH seul | 51,936 % | 0,25201 | 26 / 34 |
| Résidu BTC hors projection ETH | 51,215 % | 0,25937 | 32 / 41 |
| BTC + ETH | 54,603 % | 0,25148 | 31 / 35 |
| ETH + résidu | 51,845 % | 0,25925 | 29 / 37 |

Aucun des deux mélanges ne bat le format BTC seul. Soustraire la composante commune peut enlever du bruit mais aussi de l'information : le bras résiduel change davantage de décisions et provoque neuf erreurs nettes. Dans les rendements bruts, paire ETH+résidu et paire BTC+ETH sont deux repères de la même information ; la standardisation en blocs et les proportions de signes ne sont pas invariantes à ce changement. On ne conclut rien sur un actif externe moins couplé ou une représentation plus stable.

Précontrôle UTC à trois fixtures passé. Quatre contextes rejetés de chaque côté, aucune interpolation ; entrée jusqu'à 23 h UTC du jour précédent l’origine. Archives Binance officielles vérifiées ; empreintes dans [metrics.json](metrics.json). Rejeu `python replay.py ARCHIVES_BTC ARCHIVES_ETH TWIN.npz` avec NumPy/scikit-learn. Pas de validation confirmatoire, aucune lecture de la réserve.
