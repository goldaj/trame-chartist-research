# D1-449 DAYORDERFIT

Après [DAYWITNESS](../20261208_s3r_d1_daywitness/REPORT.md), test prédictif d'une clause d'ordre construite sur un jour entier déjà clos depuis au moins 24 h à l'origine. Sur 1 706 origines ajustées, 131 ont un ordre récupéré et le signe du premier côté change 12 décisions contre le modèle qui garde le masque et l'âge mais ignore ce signe. Le signe est nul au-delà du masque ; le réajustement des coefficients communs peut changer d'autres cas, et cette expérience n'est donc pas le routeur uniquement limité aux cas résolus évoqué dans le premier audit.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Ordre réel, par extrema horaires | 52,724 % | 0,247832 |
| Signe par clôtures horaires | 52,767 % | 0,247891 |
| Signe témoin par parité UTC | 52,919 % | 0,247919 |
| Masque et âge sans signe | 52,911 % | 0,247872 |
| Marges journalières seules | 52,479 % | 0,247879 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, écart −1,796 point, IC95 apparié par mois [−3,475 ; −0,199] ; contre masque et âge −0,187 [−0,599 ; +0,202]. Le premier côté reconstitué n'améliore pas la prédiction de demain avec cette garde. Ce résultat ne teste pas le signal d'un ordre plus récent dans une fenêtre roulante qui s'arrête explicitement avant l'origine.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/dayorderfit_d1.py). Plis mensuels, seuil et repli TWIN conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/dayorderfit_d1.py daily449/a`, répéter avec `daily449/b`.
