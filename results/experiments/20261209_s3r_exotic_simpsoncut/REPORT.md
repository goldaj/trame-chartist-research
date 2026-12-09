# H1-829 · SIMPSONCUT — la relation s’inverse quand on sépare les contextes

Sur l’ensemble du préfixe, on compare sens du corps et volume haut/bas. Puis on refait les mêmes associations séparément après une hausse et après une baisse à la minute précédente. La clause ferme seulement quand les deux groupes sont d’accord entre eux et donnent l’inverse du total. Fixture contrôlée : les deux tableaux séparés ont un déterminant de +7, leur somme −52.

| Même MONITOR, 43 800 origines, TRAIN long | Heures avec coupe | Fermeture médiane | Direction H+1 équilibrée |
|---|---:|---:|---:|
| CUT | — | — | 55,714 % |
| Inversion selon le signe précédent, 1 min | 3,45 % | 32,5 min | 55,714 % |
| Même signe des strates, total libre | 80,48 % | 19 min | 55,701 % |
| Inversion selon la parité de minute | 3,15 % | 32 min | 55,666 % |
| Inversion selon le signe précédent, 5 min | 0,25 % | 52,5 min | 55,707 % |

Le phénomène existe sur **1 512 fenêtres** et les closes sont plus rares dans TRAIN (239 en 2013–16, 115 en 2015–16). Avec le TRAIN long, 34 décisions changent, mais le score est identique à CUT (IC de l’écart [−0,028 ; +0,027] point) ; les ouvertes conservent CUT. Le témoin de parité confirme qu’une inversion de ce type peut aussi provenir d’un regroupement arbitraire. Ce n’est ni un signe de causalité ni un gain de prévision.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/simpsoncut_h1_829.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/simpsoncut_h1_829.py exotic829/c`. Or prévu sur support apparié après cotation, réserve fermée, aucun ordre.
