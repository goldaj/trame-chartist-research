# WORLD · Sélecteur en ligne sur les seuls désaccords

[Protocole gelé](PROTOCOL.md) (`79ba2c52647ec5d83b56932b2dc9cc084ab216b8`) · [Code](run.py) · [Agrégats](metrics.json) · [Sélecteur toutes origines précédent](../20261231_world_rolling_online_selector/REPORT.md).

96/96 BA des témoins statiques / gels étendus / online reproduites exactement, 48 nouvelles politiques évaluées (144 évaluations/rejeux, aucun nouvel alphabet). 16 empreintes source, 175 géométries, 6 561 mots, 188 préfixes, 120 tests préfixes du sélecteur + 120 perturbations du dernier label, quatre égalités état initial et quatre labels initiaux modifiés pour les experts. Deux exécutions CPU monothread 4,666 et 5,045 s ; sorties identiques SHA-256 `8226fa29879ea5af1164bdfffbc2f9ba9a7446a059f477f0717caa1285abec32`.

**BTC 2020–21 :** DISAGREE-180-5 atteint 58,238 % (LAST online 57,362 %, COUNT online 58,637 %, COUNT gel étendu 59,011 %). 18 changements, 12 réparations / 6 dommages ; classe 0 : 9/4, classe 1 : 3/2. Borne de différence LAST +0,089 point, COUNT online −1,266, COUNT gel −1,634. 713/731 origines gardent LAST, 16 choisissent COUNT, 2 MIGRATION. 34 changements de choix consécutifs (dont retours à LAST), pas 34 décisions modifiées. Même règle BTC 2019 : 50,440 %, contre LAST 51,005 % ; 32 changements et borne −1,995. Pas de transport. Le précédent sélecteur toutes origines avait 58,738 % sur la même période, ce lot ne l'améliore pas.

XRP 2019 58,356 % (9 changements, 5R/4D, borne −1,190 vs LAST) est le maximum du lot, aucune preuve d'un score à 60 %. 1/48 borne positive contre LAST online, 6/48 contre COUNT online, 0/48 conjointes, 1 alias LAST, 0/48 BA ≥60 %. Astuce : les désaccords sont rares ; un score conditionnel par classe ne garantit pas la réparation globale car la fréquence des désaccords et leur signe futur peuvent changer. Pas de promotion. Réserve 2022–26 fermée.

| Actif | Début année | Durée-marge (pp) | BA % | Borne absolue % | R/D vs LAST | Borne vs LAST pp | Borne vs COUNT pp | Choix LAST/COUNT/RANK/MIGRATION |
|---|---:|---|---:|---:|---|---:|---:|---|
| BTC | 2019 | 30-0 | 49.642 | 44.930 | 4/9 | -2.474 | -3.929 | 352/0/7/6 |
| BTC | 2019 | 30-5 | 49.908 | 45.143 | 3/7 | -1.972 | -3.645 | 355/0/4/6 |
| BTC | 2019 | 90-0 | 50.191 | 45.940 | 14/17 | -2.206 | -3.528 | 334/5/3/23 |
| BTC | 2019 | 90-5 | 50.739 | 46.645 | 11/12 | -1.645 | -2.602 | 342/1/1/21 |
| BTC | 2019 | 180-0 | 49.609 | 45.478 | 17/22 | -3.163 | -4.063 | 326/0/5/34 |
| BTC | 2019 | 180-5 | 50.440 | 46.036 | 15/17 | -1.995 | -2.795 | 333/0/0/32 |
| BTC | 2020 | 30-0 | 57.086 | 53.656 | 0/2 | -0.581 | -2.836 | 729/0/1/1 |
| BTC | 2020 | 30-5 | 57.236 | 53.877 | 0/1 | -0.378 | -2.661 | 730/0/1/0 |
| BTC | 2020 | 90-0 | 56.737 | 53.336 | 1/5 | -1.245 | -3.264 | 725/2/0/4 |
| BTC | 2020 | 90-5 | 57.037 | 53.604 | 1/3 | -0.682 | -2.784 | 727/2/0/2 |
| BTC | 2020 | 180-0 | 57.938 | 55.083 | 12/8 | -0.410 | -1.817 | 711/16/0/4 |
| BTC | 2020 | 180-5 | 58.238 | 55.235 | 12/6 | 0.089 | -1.266 | 713/16/0/2 |
| ETH | 2019 | 30-0 | 56.549 | 53.292 | 2/2 | -0.546 | 0.240 | 361/0/0/4 |
| ETH | 2019 | 30-5 | 56.549 | 53.292 | 2/2 | -0.546 | 0.240 | 361/0/0/4 |
| ETH | 2019 | 90-0 | 57.343 | 54.259 | 7/4 | -0.059 | 0.930 | 354/1/4/6 |
| ETH | 2019 | 90-5 | 56.491 | 52.890 | 3/3 | -0.322 | 0.059 | 359/0/2/4 |
| ETH | 2019 | 180-0 | 56.549 | 53.679 | 3/3 | -0.824 | 0.366 | 359/0/6/0 |
| ETH | 2019 | 180-5 | 56.510 | 52.893 | 0/0 | 0.000 | 0.212 | 365/0/0/0 |
| ETH | 2020 | 30-0 | 54.967 | 52.400 | 2/4 | -0.715 | -3.998 | 725/0/1/5 |
| ETH | 2020 | 30-5 | 55.298 | 52.723 | 1/1 | -0.254 | -3.651 | 729/0/1/1 |
| ETH | 2020 | 90-0 | 54.110 | 51.603 | 21/29 | -2.978 | -4.479 | 681/33/2/15 |
| ETH | 2020 | 90-5 | 55.285 | 52.858 | 18/17 | -1.418 | -3.580 | 696/26/2/7 |
| ETH | 2020 | 180-0 | 55.368 | 52.688 | 49/46 | -1.974 | -3.744 | 636/55/12/28 |
| ETH | 2020 | 180-5 | 56.307 | 53.806 | 44/35 | -0.807 | -2.588 | 652/50/10/19 |
| XRP | 2019 | 30-0 | 57.873 | 54.197 | 7/7 | -1.109 | -2.432 | 351/14/0/0 |
| XRP | 2019 | 30-5 | 57.911 | 54.351 | 5/5 | -1.047 | -2.560 | 355/10/0/0 |
| XRP | 2019 | 90-0 | 58.062 | 54.890 | 8/8 | -1.677 | -1.507 | 349/16/0/0 |
| XRP | 2019 | 90-5 | 58.100 | 54.683 | 6/6 | -1.653 | -1.812 | 353/12/0/0 |
| XRP | 2019 | 180-0 | 57.805 | 54.502 | 7/8 | -2.130 | -2.114 | 350/15/0/0 |
| XRP | 2019 | 180-5 | 58.356 | 55.061 | 5/4 | -1.190 | -1.577 | 356/9/0/0 |
| XRP | 2020 | 30-0 | 56.120 | 53.019 | 6/10 | -1.376 | -2.334 | 715/12/4/0 |
| XRP | 2020 | 30-5 | 55.959 | 52.794 | 4/9 | -1.493 | -2.493 | 718/9/4/0 |
| XRP | 2020 | 90-0 | 54.572 | 51.470 | 16/31 | -3.347 | -3.703 | 684/39/8/0 |
| XRP | 2020 | 90-5 | 55.281 | 52.453 | 11/21 | -2.506 | -3.115 | 699/26/6/0 |
| XRP | 2020 | 180-0 | 56.295 | 53.468 | 28/31 | -2.007 | -1.672 | 672/55/4/0 |
| XRP | 2020 | 180-5 | 55.182 | 52.116 | 11/22 | -2.830 | -3.120 | 698/31/2/0 |
| LTC | 2019 | 30-0 | 54.309 | 51.135 | 31/29 | -2.476 | -2.082 | 305/10/9/41 |
| LTC | 2019 | 30-5 | 52.635 | 49.017 | 21/25 | -3.944 | -3.694 | 319/8/9/29 |
| LTC | 2019 | 90-0 | 51.254 | 47.945 | 26/35 | -4.955 | -3.508 | 304/14/11/36 |
| LTC | 2019 | 90-5 | 51.254 | 47.742 | 11/20 | -4.379 | -3.500 | 334/7/6/18 |
| LTC | 2019 | 180-0 | 52.920 | 49.820 | 10/13 | -1.745 | -1.874 | 342/0/0/23 |
| LTC | 2019 | 180-5 | 52.883 | 49.416 | 2/5 | -1.937 | -2.046 | 358/0/0/7 |
| LTC | 2020 | 30-0 | 51.531 | 48.201 | 26/39 | -2.992 | -3.065 | 666/20/6/39 |
| LTC | 2020 | 30-5 | 51.127 | 47.765 | 13/29 | -3.417 | -3.440 | 689/14/2/26 |
| LTC | 2020 | 90-0 | 51.608 | 48.710 | 61/74 | -3.702 | -3.414 | 596/39/30/66 |
| LTC | 2020 | 90-5 | 50.815 | 47.666 | 29/48 | -4.023 | -3.854 | 654/17/11/49 |
| LTC | 2020 | 180-0 | 51.235 | 48.472 | 45/61 | -4.061 | -3.552 | 625/22/16/68 |
| LTC | 2020 | 180-5 | 52.690 | 49.735 | 30/35 | -1.832 | -1.748 | 666/9/5/51 |

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC` avec mêmes archives qualifiées et empreintes que le parent. Pas de données ou prédictions unitaires publiées.
