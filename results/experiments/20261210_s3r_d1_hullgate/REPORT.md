# J+1 · HULLGATE
Le parcours cumule les corps log et les déséquilibres de mèches. Le mot se ferme dès que trois positions cumulées forment un triangle contenant strictement l’origine. Ce n'est ni la boîte des signes ni toute enveloppe convexe ([contre-exemples](../20261210_gram_hull_quadrature/REPORT.md)).

Résultat long : **53,885 %** contre **54,521 % TWIN**, 297 fermetures sur 1 826 dates, 52 directions différentes, IC de l’écart [−1,484 ; +0,151] point. Brier 0,24786023 contre 0,24773583. L’orientation seule n’aide pas : sans elle, le score est 53,902 %. La boîte des signes émet sur 571 dates et atteint 53,673 %, l’ordre permuté sur 266 dates 53,563 %, et la grille fixe 52,166 %. Aucun gain établi.

Protocole préenregistré avant fit, deux rejouages identiques. Réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/hullgate_d1_867.py /tmp/hullgate867`.

**Erratum ultérieur :** [le contrôle D1-864…869](../20261210_valid_daily_clock_sweep/REPORT.md) distingue l’agrégation décalée utilisée ici de son alignement UTC corrigé.
