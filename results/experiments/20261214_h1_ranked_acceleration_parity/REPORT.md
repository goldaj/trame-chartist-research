# H+1 — Le contraste d’accélération minute ne dépasse pas CUT

Entraînement sur 8 782 heures 2016, puis 8 758 heures communes avec CUT en 2021. Étiquettes vérifiées identiques sur chaque heure appariée, fixture de retournement du mot satisfaite. Le contrôle final écarte explicitement les bougies dont la clôture passerait à l’année suivante ; une origine d’entraînement au bord initialement calculée a été retirée avant les résultats retenus.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| CUT local | **53,808 %** | 0,248223 |
| Contraste d’accélération | 51,811 % | 0,249743 |
| Pas le plus ample, sans position | 50,512 % | 0,250064 |
| Majorité des signes | 51,735 % | 0,249969 |
| Paires permutées | 49,724 % | 0,250701 |

L'ordre apparié fait mieux que son témoin permuté en valeur brute, mais seulement +0,077 point face à la majorité des signes, sans estimation confirmatoire de cet écart. Contre CUT : **−1,997 points**, IC95 apparié descriptif [−3,578 ; −0,503], 1 827 corrections et 2 022 dégâts. Ce modèle est un concurrent à un seul champ, pas un test de greffe sur CUT. Pas de promotion, réserve exclue du calcul retenu.

Gel `18ce3e93578ebb7383a98a49950a8960bdf104c0`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz CUT_GELÉ.npz` (NumPy et scikit-learn). Pas de résultats par origine publiés.
