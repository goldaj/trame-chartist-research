# D1-713 ANTICHAIN · Deux forces, huit bougies retenues

**53,774 %** quand toutes les bougies non dominées en corps/mèche reçoivent une place dans le token. Le témoin plus simple qui ne garde que les maxima de chaque axe fait **54,275 %** et TWIN **54,521 %**. Les deux critères donnent une structure distincte, mais ce test ne montre aucun gain sur la direction.

| Lecture | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Front des deux axes | 53,774 % | 0,247664 | 74 / 89 |
| Maxima des axes séparés | 54,275 % | 0,247814 | 96 / 101 |
| Mèches décalées de cinq heures | 53,588 % | 0,247894 | 85 / 103 |
| Six marges sans sélection | 53,944 % | 0,247586 | 75 / 86 |

La médiane est **8/24 bougies retenues**, contre **4/24** après décalage et **2/24** pour les maxima indépendants. Les membres du front changent dans **100 % des fenêtres** par rapport à chacun de ces deux témoins. Le témoin décalé préserve les histogrammes des axes mais change aussi la taille du front : il ne sépare donc pas à lui seul interaction et densité. L'écart vs marges est de −0,170 point, IC95 % par mois −0,900 à +0,569 ; pas de gain de Brier face à elles non plus.

Le front exige qu'une bougie domine sur les deux amplitudes relatives et strictement sur au moins une. Les égalités ne s'excluent donc pas par ordre arbitraire. Le test synthétique distingue deux axes incomparables à distribution inchangée, vérifie les égalités, l'unité et l'invariance de préfixe. Lecture des 24 dernières bougies entièrement achevées avant prévision. 1 826 jours 2017–21, 1 706 ajustés et 120 gardent TWIN, embargo 20 jours. Réserve 2022–26 intacte.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/antichain_d1_713.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/antichain_d1_713.py daily713/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.
