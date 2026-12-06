# D1-04 · CONTEXT

Le mélange forme du dernier jour / régime passé **baisse la précision équilibrée à 52,82 %** (53,27 % en additif). Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Additif forme + régime | 53,27 % | 0,248254 |
| Frugal, produit directionnel seul | 53,62 % | 0,248155 |
| CONTEXT, huit interactions | 52,82 % | 0,247432 |
| Témoin à régime décalé | 53,16 % | 0,247753 |

CONTEXT – additif : −0,46 point, IC mensuel apparié 95 % −2,32 à +1,38 point, 2/5 années gagnantes. CONTEXT – témoin décalé : −0,34 point, IC −2,47 à +2,03 points, 2/5 années. Le Brier est descriptivement meilleur de 0,33 % relatif contre l'additif, mais ce n'est pas le critère préinscrit, ni une preuve d'amélioration de la direction. Le candidat ne franchit pas le seuil et n'est pas retenu.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_04_CONTEXT.md) : `d70a7b591f21f5f44eef728eb40b6d0c6f40c4f1`. Tests synthétiques : régime plat et monotone connus, état passé indépendant du jour actif, témoin distinct, invariance d'échelle et au futur. Double exécution CPU monothread : mêmes JSON et NPZ privé octet pour octet, [empreintes, plis et agrégats](metrics.json). Réexécuter avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.context --data input --out daily04`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas multiplier les interactions UTC. Tester une autre représentation : signature ordinale du temps passé à l'intérieur/extérieur du range de la veille, comparée au même intérieur/extérieur de quartiles d'activité avec largeur appariée, et conserver une variante de simple position terminale.
