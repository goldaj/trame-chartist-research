# H1-957 · LATTICESCALE
Le même test d’aires est appliqué aux bougies de 1 min, 5 min et 1 h, toutes closes à la même limite. La fusion corrige quand H1 et au moins une échelle fine ferment : **31 615 fenêtres sur 43 800**. H1 seul reproduit exactement le résultat [H1-956](../20261210_s3r_exotic_lattice/REPORT.md), 55,754 %. M1 seul donne 55,668 % et M5 seul 55,632 %. En appliquant la même porte à H1 mais sans champs M1/M5, on obtient 55,667 %.

La fusion complète atteint **55,621 %** contre **55,714 % CUT** (écart −0,094 point, IC mensuel [−0,185 ; −0,001]), avec 525 décisions changées. Le Brier se dégrade également (0,24567672 contre 0,24564200). Le manque de gain ne vient pas d'une absence de lignes M1 sur la cohorte : les 43 800 origines sont appariées. La fusion testée n’aide pas, sans conclure pour d’autres façons de synchroniser les coupures ou de calculer les bougies.

Sources Bitstamp M1/H1 épinglées ; contrôle d’absence et d’alignement, deux rejouages identiques, réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/latticescale_h1_957.py /tmp/latticescale957`.

**Erratum ultérieur :** [l’audit D1-870 a identifié une convention d’horloge différente de celle annoncée](../20261210_s3r_d1_latticexv/REPORT.md#erratum-dhorloge). Le score est conservé pour le découpage réellement utilisé ; il ne valide pas l’horloge annoncée.
