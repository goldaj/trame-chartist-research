# D1 : décaler d’une heure la vue d’entraînement ne crée pas de gain

Sur **1 074 jours appariés** de 2019–21, TWIN **55,179 %**. Les mêmes **487 jours TRAIN** sont utilisés par chaque bras ; doubler les représentations ne double ni le nombre de dates ni le poids d’apprentissage. Les trois premiers bras infèrent tous sur la vue récente.

| Décodage | Précision équilibrée | Réparations / dommages |
|---|---:|---:|
| Appris sur vue récente | 50,687 % | 255 / 296 |
| Appris sur vue précoce | 51,065 % | 274 / 307 |
| Appris sur les deux vues au même poids par date | 50,615 % | 263 / 303 |
| Moyenne des deux prévisions, chacune à sa phase | 51,872 % | 259 / 285 |

L'augmentation elle-même recule de **0,072 point** vs vue récente seule. La moyenne gagne face aux deux modèles mais reste **3,31 points sous TWIN**, et son IC mensuel de différence est [−7,599 ; +0,758] points. La possibilité d'ajouter deux points de vue n'implique pas que le second apporte de l'information indépendante : les deux fenêtres ont 21 heures communes sur 22.

Trois fixtures UTC passées, 243 dates TRAIN et 21 MONITOR sans contexte complet (dont le début de l’historique Binance), et exclusion préalable du bord de séparation. Source Binance BTCUSDT vérifiée : 53 ZIP, 56 lignes hors grille écartées avant calcul ; aucune interpolation. Fenêtres finissant à 22 h et 23 h UTC du jour précédent l'origine. Rejeu `python replay.py ARCHIVES_BTC TWIN.npz` avec NumPy/scikit-learn, empreintes dans [metrics.json](metrics.json). Réserve 2022–26 fermée.
