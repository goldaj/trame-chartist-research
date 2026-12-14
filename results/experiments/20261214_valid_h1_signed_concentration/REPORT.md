# H+1 · Concentrer le mouvement d’un côté ne désigne pas les bonnes bascules

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 10 365 désaccords TRAIN ; 3 348/3 060 désaccords admissibles sur deux grilles de 8 760 heures, sans exclure du score le repli CUT.

| Bloc ajouté au contexte | 2020 | 2021 |
|---|---:|---:|
| Contexte seul = CUT | **56,830 %** | **53,807 %** |
| Net relatif et variation totale | 56,826 % | 53,759 % |
| + Concentration non signée | 56,815 % | 53,747 % |
| + Concentration orientée par CUT | 56,814 % | 53,701 % |
| Placebo concentration J−7 | 56,753 % | 53,790 % |

La vue orientée corrige 8 cas et en abîme 9 en 2020 ; 10 contre 19 en 2021. Bornes par mois −0,095 et −0,186 point, et respectivement 65,45 % / 96,24 % des placebos appariés font au moins aussi bien. Le classement reste proche du hasard parmi les désaccords (AUROC 0,516 / 0,511). Oracle conditionnel après réponses 74,026 % / 70,644 %, sans valeur de prévision. Rien à promouvoir, même par rapport aux témoins sans orientation. Horloge vérifiée ; `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py CUT_NPZ CENSOR_NPZ DOSSIER_M1`. Aucun prix individuel ni réserve.
