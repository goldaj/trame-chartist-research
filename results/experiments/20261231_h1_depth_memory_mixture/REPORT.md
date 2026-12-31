# H1 · Mélanger probabilités à mémoires courte et longue ne dépasse pas le meilleur état

[Protocole](PROTOCOL.md), gel `c680f6ca289f7c676bf80cf1f7f2a08ae689abdf` · [Code](audit.py) · [Agrégats](metrics.json) · [Parent profondeur préquentielle](../20261231_h1_depth_prequential_isolation/REPORT.md). 32/32 BA online longues/courtes parent reproduites exactement, 48 mélanges nouveaux évalués, 80 évaluations/rejeux (zéro nouvel alphabet). 16 SHA,1024 fixtures de profondeur,364 préfixes parité, quatre préfixes par état et fenêtre, invariants de mélange et premier label pertur­bé après prévision. Deux reprises monothread 6,508 et 6,506 s, SHA-256 identique `2658b06163359ba46b04b7ba53a9a029aa458c406f03c8230fd3097898d3aaf5`.

**0/48** mélanges à borne BA positive contre leur propre état long ; 16/48 contre le propre état court, aucun contre les deux. Ni Brier équilibré ni log-loss équilibrée : 0/48 bornes positives contre les deux états. Le mélange réduit parfois la perte de la mémoire courte, mais ne montre pas de surplus d'information par rapport à la mémoire longue. 0/18 réels à borne BA positive contre LAST ou COUNT du même mélange, 0/18 à bornes positives Brier ou log-loss contre les deux. 9/48 alias de LAST (dont LAST lui-même), aucun BA≥60.

**DEPTH-TAIL-ONLY récent, w=.25** 57,180 % ; 2 réparations en hausse et 0 dommage par rapport à la longue mémoire, borne 0 ; borne +0,344 point vs courte mais −0,375 LAST et −0,478 COUNT. Gain Brier équilibré vs état long −0,194 ×10⁻³ (borne −0,636), vs court borne +0,296 ×10⁻³. **DEPTH-RANGE récent w=.25** 57,012 %, inférieur à l'état long 57,377 % (10R/15D ; classe0 4R10D, classe1 6R5D), borne −1,122 pp ; marge −0,708 LAST et −0,746 COUNT. Les scores ne justifient pas de changer le poids en fonction du résultat DEV. Le maximum du lot 57,497 % vient du contrôle retardé LAG-DEPTH-TAIL-ONLY w=.75 (26R20D vs long, b−0,337). Son gain contre la courte n'est pas confirmé. 

| Fenêtre | Modèle | Poids mémoire courte | BA % | Borne vs long pp | Borne vs court pp | Borne LAST pp | Borne COUNT pp | Borne Brier long ×10⁻³ | Borne Brier court ×10⁻³ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | LAST | 0.25 | 54.954 | 0.000 | 0.000 | 0.000 | -0.386 | -0.204 | -0.302 |
| 0 | COUNT8 | 0.25 | 54.954 | -0.770 | 1.237 | -0.391 | 0.000 | -1.086 | 2.312 |
| 0 | DEPTH-RANGE | 0.25 | 55.176 | -0.984 | -0.079 | -0.724 | -0.845 | -0.821 | 0.940 |
| 0 | LAG-DEPTH-RANGE | 0.25 | 54.918 | -0.461 | 0.502 | -0.461 | -0.620 | -0.429 | 0.003 |
| 0 | DEPTH-BODY | 0.25 | 54.930 | -0.993 | -0.644 | -0.974 | -0.936 | -0.497 | 0.190 |
| 0 | LAG-DEPTH-BODY | 0.25 | 54.954 | 0.000 | 0.134 | 0.000 | -0.386 | -0.776 | 0.955 |
| 0 | DEPTH-TAIL-ONLY | 0.25 | 55.097 | 0.000 | 0.989 | -0.252 | -0.431 | -0.641 | 0.590 |
| 0 | LAG-DEPTH-TAIL-ONLY | 0.25 | 54.954 | 0.000 | -1.281 | 0.000 | -0.386 | -0.326 | -0.310 |
| 0 | LAST | 0.5 | 54.954 | 0.000 | 0.000 | 0.000 | -0.304 | -0.447 | -0.164 |
| 0 | COUNT8 | 0.5 | 54.323 | -1.958 | 0.775 | -1.570 | 0.000 | -2.758 | 2.105 |
| 0 | DEPTH-RANGE | 0.5 | 54.217 | -2.510 | -0.793 | -2.143 | -1.648 | -1.880 | 0.861 |
| 0 | LAG-DEPTH-RANGE | 0.5 | 54.311 | -1.364 | -0.114 | -1.364 | -1.298 | -1.154 | 0.263 |
| 0 | DEPTH-BODY | 0.5 | 55.259 | -0.719 | -0.254 | -0.615 | -0.108 | -1.173 | 0.302 |
| 0 | LAG-DEPTH-BODY | 0.5 | 54.547 | -0.781 | -0.184 | -0.781 | -0.745 | -1.809 | 0.883 |
| 0 | DEPTH-TAIL-ONLY | 0.5 | 54.861 | -0.530 | 0.797 | -0.390 | -0.406 | -1.447 | 0.547 |
| 0 | LAG-DEPTH-TAIL-ONLY | 0.5 | 54.711 | -0.452 | -1.444 | -0.505 | -0.525 | -0.873 | 0.018 |
| 0 | LAST | 0.75 | 54.954 | 0.000 | 0.000 | 0.000 | -0.016 | -0.731 | -0.063 |
| 0 | COUNT8 | 0.75 | 53.543 | -3.253 | 0.304 | -2.843 | 0.000 | -5.108 | 1.355 |
| 0 | DEPTH-RANGE | 0.75 | 55.125 | -1.806 | 0.670 | -1.441 | -0.424 | -3.164 | 0.551 |
| 0 | LAG-DEPTH-RANGE | 0.75 | 54.219 | -1.753 | 0.049 | -1.753 | -1.030 | -2.178 | 0.265 |
| 0 | DEPTH-BODY | 0.75 | 54.902 | -1.493 | -0.356 | -1.407 | -0.295 | -2.037 | 0.234 |
| 0 | LAG-DEPTH-BODY | 0.75 | 53.911 | -2.428 | -0.386 | -2.428 | -1.509 | -3.088 | 0.569 |
| 0 | DEPTH-TAIL-ONLY | 0.75 | 54.052 | -1.765 | 0.218 | -1.579 | -0.840 | -2.398 | 0.350 |
| 0 | LAG-DEPTH-TAIL-ONLY | 0.75 | 54.699 | -0.993 | -1.114 | -1.054 | -0.311 | -1.680 | 0.124 |
| 1 | LAST | 0.25 | 57.019 | 0.000 | 0.000 | 0.000 | -0.443 | -0.169 | -0.158 |
| 1 | COUNT8 | 0.25 | 56.839 | -0.764 | -1.481 | -0.810 | 0.000 | -0.801 | 0.533 |
| 1 | DEPTH-RANGE | 0.25 | 57.012 | -1.122 | -0.410 | -0.708 | -0.746 | -0.864 | 0.854 |
| 1 | LAG-DEPTH-RANGE | 0.25 | 56.948 | -0.303 | 0.065 | -0.303 | -0.627 | -0.661 | 0.408 |
| 1 | DEPTH-BODY | 0.25 | 56.187 | -1.510 | -0.697 | -1.670 | -1.666 | -0.516 | -0.051 |
| 1 | LAG-DEPTH-BODY | 0.25 | 57.019 | 0.000 | -1.170 | 0.000 | -0.443 | -0.589 | 0.314 |
| 1 | DEPTH-TAIL-ONLY | 0.25 | 57.180 | 0.000 | 0.344 | -0.375 | -0.478 | -0.636 | 0.296 |
| 1 | LAG-DEPTH-TAIL-ONLY | 0.25 | 57.022 | -0.151 | -1.588 | -0.151 | -0.467 | -0.146 | -1.232 |
| 1 | LAST | 0.5 | 57.019 | 0.000 | 0.000 | 0.000 | -0.385 | -0.357 | -0.085 |
| 1 | COUNT8 | 0.5 | 56.479 | -1.477 | -1.485 | -1.573 | 0.000 | -2.196 | 0.944 |
| 1 | DEPTH-RANGE | 0.5 | 56.982 | -1.304 | -0.165 | -0.709 | -0.630 | -1.994 | 0.831 |
| 1 | LAG-DEPTH-RANGE | 0.5 | 56.959 | -0.806 | 0.334 | -0.806 | -0.698 | -1.583 | 0.561 |
| 1 | DEPTH-BODY | 0.5 | 56.292 | -1.682 | -0.299 | -1.699 | -1.553 | -1.152 | 0.111 |
| 1 | LAG-DEPTH-BODY | 0.5 | 56.397 | -1.211 | -1.696 | -1.211 | -1.148 | -1.383 | 0.426 |
| 1 | DEPTH-TAIL-ONLY | 0.5 | 57.098 | -0.384 | 0.431 | -0.148 | -0.325 | -1.433 | 0.359 |
| 1 | LAG-DEPTH-TAIL-ONLY | 0.5 | 57.101 | -0.222 | -1.530 | -0.222 | -0.328 | -0.494 | -0.627 |
| 1 | LAST | 0.75 | 57.019 | 0.000 | 0.000 | 0.000 | -0.986 | -0.567 | -0.033 |
| 1 | COUNT8 | 0.75 | 56.840 | -1.363 | -0.975 | -1.401 | 0.000 | -4.207 | 0.745 |
| 1 | DEPTH-RANGE | 0.75 | 56.916 | -1.402 | -0.005 | -0.863 | -1.316 | -3.373 | 0.553 |
| 1 | LAG-DEPTH-RANGE | 0.75 | 56.722 | -1.199 | 0.117 | -1.199 | -1.627 | -2.777 | 0.418 |
| 1 | DEPTH-BODY | 0.75 | 56.368 | -1.621 | 0.000 | -1.619 | -2.045 | -1.900 | 0.128 |
| 1 | LAG-DEPTH-BODY | 0.75 | 56.979 | -1.319 | -0.364 | -1.319 | -1.647 | -2.369 | 0.307 |
| 1 | DEPTH-TAIL-ONLY | 0.75 | 56.935 | -0.811 | 0.431 | -0.390 | -0.996 | -2.404 | 0.263 |
| 1 | LAG-DEPTH-TAIL-ONLY | 0.75 | 57.497 | -0.337 | -0.678 | -0.337 | -0.708 | -1.043 | -0.216 |

Fenêtres 0 août–septembre 2019, 1 novembre–décembre 2019. Brier/log-loss class-balanced, interprétation sous prior égal et non calibration de probabilité de marché. Rejouer depuis le même parent `python audit.py <parent.py> <H1 TRAIN> <H1 Q3> <H1 Q4> <H1 2019>` ; 16 empreintes internes. Aucune valeur brute ni prévision unitaire publiée. Pas de promotion ; réserve fermée.
