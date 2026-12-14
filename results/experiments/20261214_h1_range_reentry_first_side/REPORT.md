# H+1 — Le premier retour dans la plage précédente reste sous CUT

Train 8 781 heures 2016, test 8 757 heures communes de 2021 et étiquettes exactement appariées à CUT.

| Bras | Précision équilibrée |
|---|---:|
| CUT local | **53,814 %** |
| Premier retour dans la plage | 50,910 % |
| Première sortie | 50,614 % |
| Dernier retour | 51,153 % |
| Occupation hors plage sans ordre | 51,079 % |

Le retour non nul s’observe sur **4 084 / 8 757** heures : la faiblesse ne vient pas d’un manque d’occurrences. La tête autonome répare 1 839 décisions et en dégrade 2 063 face à CUT ; IC95 descriptif de l’écart [−4,210 ; −1,663] points. La frontière précise n’apporte pas de gain sur le dernier retour ni le comptage d’occupation. La collision à histogramme identique est vérifiée ; plage de l’heure précédente seulement, pas d’inférence d’un passage par l’intérieur si l’on a changé de côté entre deux clôtures. Aucun niveau n’est promu, aucun accès réserve.

Gel `03996a0e0bd9568ea4f2ebc36072cef564ce5f63`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz CUT_GELÉ.npz` (NumPy, scikit-learn). Aucune publication par cas.
