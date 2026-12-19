# Le contexte quotidien n'identifie pas les fausses hausses de CUT
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 13 154 cas d’entraînement où CUT disait hausse, 17 520 heures communes de monitoring, dont 8 783 hausses prédites par CUT. Joindre seulement la dernière journée close strictement ancienne ; les plages sans actions du filtre gardent CUT. Aucune réserve.

| Règle | Exactitude équilibrée | Rappel hausse | Rappel non-hausse |
|---|---:|---:|---:|
| CUT | 55,31 % | 55,32 % | 55,30 % |
| Filtre sans marge TWIN | 53,79 % | 28,30 % | 79,27 % |
| Avec marge TWIN récente | 53,77 % | 28,34 % | 79,21 % |
| Avec marge TWIN retardée d'une semaine | 53,88 % | 28,61 % | 79,14 % |

Le filtre enlève des fausses hausses, mais aussi trop de vraies : **2 048 réparations / 2 417 dégradations**. La marge journalière ne change que 34 décisions par rapport au témoin sans TWIN, n'établit aucun effet bénéfique (borne −0,07 point) et reste sous CUT (borne −2,08). [La décomposition des erreurs](../20261219_h1_cut_year_confusion/REPORT.md) cible un symptôme, pas une règle d'action. Cette famille est rejetée sans réajuster sa coupure sur ces dates. Double rejeu identique : `f91a33b94361690bfa2f3fa80ba0719a3b85db58d75e55af20db84a0aef6ec75`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py CUT.npz TWIN.npz`.