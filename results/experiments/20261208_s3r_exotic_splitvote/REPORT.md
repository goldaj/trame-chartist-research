# H1-526 SPLITVOTE

Deux lectures parallèles, par corps et asymétrie des mèches. L'ordre des correspondances change les mesures d'accord ou d'édition sur 38 320/43 056 fenêtres (89,00 %). La distance d'édition seule change sur 29 050 (67,47 %), et coûte en moyenne 45,92 % de la longueur réelle contre 42,20 % déphasée. Ajouter l'accord change 137 décisions vs marges seules.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Accord et édition réels | 55,706 % | 0,245645 |
| Accord et édition déphasés | 55,707 % | 0,245646 |
| Deux marges | 55,686 % | 0,245645 |
| Corps seuls | 55,682 % | 0,245631 |
| Mèches seules | 55,705 % | 0,245656 |
| CUT | 55,714 % | 0,245642 |

Écart réel−déphasé −0,0004 point, IC95 apparié par mois [−0,054 ; +0,050] ; contre CUT −0,008 [−0,127 ; +0,120]. Les deux lectures sont bien différentes, mais savoir à quel moment elles s'accordent ne rend pas la direction plus prévisible ici.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/splitvote_h1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli CUT conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/splitvote_h1.py exotic526/a` ; répéter avec `exotic526/b` et comparer les fichiers.
