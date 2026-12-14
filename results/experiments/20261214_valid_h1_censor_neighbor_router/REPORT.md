# H+1 · Les voisins de confiance ne retrouvent pas les erreurs de CUT

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 10 430 désaccords pour apprendre en 2017–19, 8 760 heures par année MONITOR avec repli CUT hors des 3 349/3 063 heures admissibles.

| Routeur | BA 2020 | BA 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Marge CUT, k64 | 55,189 % | 53,626 % |
| Quatre marges, k64 | 55,768 % | 53,654 % |
| Quatre marges, strates, k64 | 55,883 % | 53,438 % |
| Quatre marges, strates, k256 | 56,139 % | **53,830 %** |
| Oracle qui connaît chaque réponse | 74,037 % | 70,655 % |

Le k256 de 2021 n’ajoute que **0,023 point** (251 réparations, 249 dommages, borne à 95 % −0,326 point, 23,39 % des placebos appariés au moins aussi bons). En 2020, il retranche 0,691 point. Toutes les AUROC sur désaccords vont de 0,483 à 0,522. Rejet de cette famille à quatre marges en sélection ; pas de réoptimisation de k ou du seuil sur les mêmes années. La capacité oracle ne témoigne que de la diversité d'erreurs utilisable *après coup*. Un prochain essai doit fournir une information indépendante des marges, pas une distance de plus.

`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py CUT_NPZ CENSOR_NPZ`. Hashs exigés ; aucune prédiction par cas, prix ni réserve.
