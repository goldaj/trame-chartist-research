# BTC J+1 : le désaccord latent ne bat pas TWIN

Les cinq scores de la banque gelée partagent une première composante qui explique **87,70 %** de leur variance standardisée sur TRAIN. Cela mesure la redondance des scores, pas leur pouvoir de prévision. L'ACP, les échelles et les régressions ont été ajustées sur 1 095 jours de 2017–2019 exclusivement ; aucune donnée de la réserve n'a été lue. Évaluation commune sur 731 jours en 2020/21.

| Prévision | Balanced accuracy | 2020 | 2021 | Réparations / erreurs ajoutées vs TWIN |
|---|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | 0 / 0 |
| Marge seule recalibrée | 55,722 % | 56,935 % | 54,239 % | 12 / 14 |
| Marge + composantes 1 à 3 | 52,529 % | 50,378 % | 54,317 % | 92 / 112 |
| Marge + composantes 2 à 4 | 51,876 % | 48,785 % | 54,598 % | 87 / 112 |
| Marge + projection aléatoire de même dimension | 52,376 % | 50,312 % | 54,077 % | 83 / 105 |

Enlever la variation commune perd **4,440 points** contre TWIN (bootstrap apparié par semaine à 95 % [−8,006 ; −0,930] points) et fait moins bien que la projection aléatoire. Le décrochage est plus fort en 2020. Ce test n'établit pas l'absence de tout signal de désaccord mais ne soutient pas ces descripteurs sur ce lot. **Aucune promotion, aucun résultat confirmatoire.**

Reproduire : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py chemin/vers/daily39/private_predictions.npz` (Python 3.12.16 ; NumPy 2.3.5 ; SciPy 1.17.0 ; scikit-learn 1.8.0). Le hash logique de l'entrée est vérifié. [Protocole](PROTOCOL.md) · [Mesures](metrics.json).
