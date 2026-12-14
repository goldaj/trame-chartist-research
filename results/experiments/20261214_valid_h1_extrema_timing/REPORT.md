# H+1 · L’ordre des extrêmes ne repère pas les corrections à faire

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). TRAIN 10 365 désaccords, 8 760 heures par année MONITOR (3 349/3 063 désaccords admissibles) ; même repli CUT sur la grille entière.

| Bloc ajouté au routeur | BA 2020 | BA 2021 |
|---|---:|---:|
| Contexte seul = CUT | 56,830 % | **53,807 %** |
| Rendement et étendue | **56,848 %** | 53,736 % |
| Ordre et délai entre extrêmes | 56,830 % | 53,784 % |
| Ordre + rendement et étendue | 56,800 % | 53,744 % |
| Ordre de la semaine précédente | 56,830 % | **53,807 %** |

L’ordre seul ne change aucune direction en 2020 ; en 2021, il améliore légèrement le classement sur désaccords (AUROC 0,518 vs 0,508), mais **ses deux bascules aggravent** CUT. Le témoin rendement/étendue fait 9 réparations/7 dommages, puis 6/12, et les bornes par mois sont négatives. Oracle séparé : 74,037 % / 70,655 %, conditionné à la connaissance de la réponse. Ne pas traiter une minuscule progression de classement ou un oracle élevé comme une validation ; ne pas retoucher le seuil sur ces années.

`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py CUT_NPZ CENSOR_NPZ DOSSIER_M1`. Dernière clôture requise antérieure à l’origine et aucun prix, cas individuel ou réserve.
