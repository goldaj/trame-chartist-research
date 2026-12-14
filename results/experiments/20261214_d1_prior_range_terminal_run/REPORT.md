# J+1 — La persistance hors plage n’aide pas la direction

Entraînement 363 jours complets en 2016, puis 362 jours 2021 appariés à TWIN avec cibles identiques. Les trois fixtures UTC et la collision de mots à même histogramme et dernier signe passent.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN local | **55,853 %** | 0,250129 |
| Série terminale hors plage | 52,623 % | 0,247115 |
| Dernière bande seule | 53,493 % | 0,247695 |
| Occupation nette sans ordre | 53,603 % | **0,246490** |
| Série initiale | 49,292 % | 0,250069 |

La durée du dernier séjour ne compense pas l’information perdue ailleurs : elle fait moins bien que la dernière bande seule et le simple histogramme à seuil fixé. La tête autonome répare 68 décisions et en dégrade 78 face à TWIN ; différence −3,230 points, IC95 descriptif [−9,721 ; +3,148]. La baisse nominale de Brier face à TWIN n'est pas isolée de l'occupation simple et ne prouve pas une amélioration directionnelle ou un gain confirmatoire. Pas de greffe ni changement de seuil, données individuelles non publiées, aucune période réservée analysée.

Gel `fc621b910e8d22bb396a2729dcdd603b73efeae9`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy, scikit-learn).
