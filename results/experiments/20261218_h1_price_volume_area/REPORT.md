# TRAME : aire orientée prix-volume à H+1

**Pas de gain.** L'aire encode, sur les 15, 30 et 60 dernières minutes fermées, si les variations de prix précèdent ou suivent les variations d'activité. Elle ne suppose pas de connaître le sens des transactions. Le témoin entrecroise les mêmes observations déjà connues, uniquement en décalant la séquence de volumes à l'intérieur de chaque fenêtre.

| Variante | Balanced accuracy, BTC 2020/21 | Réparations / erreurs introduites vs CUT |
|---|---:|---:|
| CUT | **55,31 %** | 0 / 0 |
| Statique prix-volume | 54,85 % | 445 / 535 |
| Statique + aire réelle | 54,83 % | 452 / 546 |
| Statique + aire décalée | 54,85 % | 451 / 541 |

Aire réelle contre CUT : −0,48 point, intervalle bootstrap par blocs de jours à 95 % [−0,81 ; −0,16]. Contre le modèle statique : −0,022 point, intervalle [−0,149 ; +0,105]. L'ordre prix-volume testé n'améliore donc pas le témoin statique et le candidat complet est derrière CUT dans les deux années. Cela ne teste ni volume acheteur ni données de carnet. Pas de retouche des fenêtres ni de promotion.

26 277 origines d'ajustement 2017–2019, 17 520 origines de suivi, 100 % d'accord entre l'étiquette appariée et le contrôle de clôture. Input M1 Bitstamp annuel, pas de réserve 2022–2026. Reproduction : `OPENBLAS_NUM_THREADS=1 python run.py /chemin/vers/trame-recovery /chemin/vers/exotic115/private_predictions.npz` (Python 3, NumPy, pandas, SciPy, scikit-learn).

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
