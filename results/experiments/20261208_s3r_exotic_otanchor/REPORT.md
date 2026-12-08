# H1-529 OTANCHOR

Le token encode le coût de réaligner dans le temps les mouvements positifs et négatifs, chaque polarité ramenée à une masse de un. Dans 91,62 % des blocs les deux polarités sont présentes. La permutation intérieure d'une paire change la distance moyenne ou la dernière dans 43 054/43 056 fenêtres (99,995 %). Coût moyen réel 0,483703, permuté 0,488112. Les champs non signés changent 101 décisions vs transport signé seul.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Transport complet | 55,575 % | 0,245507 |
| Même token permuté | 55,572 % | 0,245502 |
| Transport signé seulement | 55,615 % | 0,245505 |
| Marges seules | 55,634 % | 0,245502 |
| CUT | 55,714 % | 0,245642 |

Écart complet−CUT −0,139 point, IC95 apparié par mois [−0,321 ; +0,044] ; contre permutation +0,003 [−0,071 ; +0,077]. Une variation numérique de presque chaque token n'implique pas de signal directionnel ; l'ablation des deux champs non signés est meilleure en score ponctuel.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/otanchor_h1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli CUT conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/otanchor_h1.py exotic529/a` ; répéter avec `exotic529/b` et comparer les fichiers.
