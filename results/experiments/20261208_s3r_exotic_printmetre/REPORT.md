# H1-539 PRINTMETRE

Chaque clause consomme un budget de transactions connu à la fin du préfixe. Cette horloge et celle du volume total donnent 10 162 frontières différentes sur 36 639 fenêtres ajustables (27,74 %), mais 53 prévisions directionnelles seulement. La clause est close dans toutes les fenêtres avec les comptes et toutes sauf six avec le volume.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Horloge par nombre d'échanges | 55,724 % | 0,245628 |
| Horloge par volume | 55,740 % | 0,245625 |
| Coupe fixe | 55,682 % | 0,245627 |
| Marges seules | 55,717 % | 0,245634 |
| CUT | 55,714 % | 0,245642 |

Écart comptes−fixe +0,042 point, IC95 apparié par mois [+0,013 ; +0,071] ; contre volume −0,016 [−0,048 ; +0,017] et contre CUT +0,010 [−0,053 ; +0,079]. Les coupes variables sont différentes de l'horloge fixe, mais aucun gain opposable à CUT, et le compte d'échanges ne bat pas le volume. Ne pas réoptimiser le budget sur les mêmes origines.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/printmetre_h1.py). Plis mensuels, seuil et repli CUT conservés. Fixtures et deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/printmetre_h1.py exotic539/a` ; répéter avec `exotic539/b`.
