# Rang de volume conditionné à la polarité H1

**Non promu.** [Gel préalable](PREREGISTRATION.md) `f8974c7ea9c735045216357012c69aa0e3e39c8c`; [code](run.py), [agrégats](metrics.json). Réserve 2022–2026 fermée.

16 SHA-256 de sources vérifiées, 4215 TRAIN/4416 CAL, 2 × 1335 origines 2019, 100/100 BA parent reproduites, 12 scores nouveaux, 112 évaluations/rejeux. 6 561 fixtures (2 106/3 240/3 429 distinctions de classes par rotation), 364 préfixes; 2 exécutions CPU exactes 16,952 et 16,813 s, SHA-256 output `1467283e94bd34e231495e3db062361d215b7fc570ad37e91939610e7b37cc7c`. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py <2018S1> <2018Q3> <2018Q4> <2019>`. Aucune donnée individuelle publiée.

|Fenêtre|Bras|BA %|b LAST|b COUNT8|b rotation|R/D vs LAST|Support double|Cap double %|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|2019AugSep|POL-VOLUME|54.954|0.000|-0.632|0.000|0/0|1319/1335|54.993|
|2019AugSep|POL-VOLUME-ROT|54.954|0.000|-0.632|0.000|0/0|1324/1335|54.954|
|2019AugSep|POL-AMPLITUDE|54.680|-1.337|-1.679|-1.337|37/44|1321/1335|54.954|
|2019AugSep|POL-AMPLITUDE-ROT|54.954|0.000|-0.632|-0.753|0/0|1324/1335|55.075|
|2019AugSep|POL-DIFFERENCE|54.861|-0.353|-0.802|-0.729|2/3|1327/1335|55.464|
|2019AugSep|POL-DIFFERENCE-ROT|54.897|-0.588|-1.011|-0.611|8/8|1335/1335|55.392|
|2019NovDec|POL-VOLUME|57.019|0.000|-0.157|0.000|0/0|1321/1335|57.019|
|2019NovDec|POL-VOLUME-ROT|57.019|0.000|-0.157|0.000|0/0|1319/1335|57.019|
|2019NovDec|POL-AMPLITUDE|56.218|-1.832|-1.835|-1.832|39/51|1318/1335|57.019|
|2019NovDec|POL-AMPLITUDE-ROT|57.019|0.000|-0.157|-0.251|0/0|1330/1335|57.101|
|2019NovDec|POL-DIFFERENCE|56.712|-0.697|-0.708|-0.701|1/5|1321/1335|57.683|
|2019NovDec|POL-DIFFERENCE-ROT|56.941|-0.385|-0.403|-0.227|1/2|1335/1335|57.323|

### Lecture

- POL-VOLUME vrai et contrôle : exact LAST pendant **2 670 heures**, malgré différents rangs et support double 1319/1 335 puis 1321/1 335. Les cellules n'offrent presque aucune marge dans ces fenêtres. Le classement du volume conditionnel n'est pas le classement du rendement absolu, mais le décodeur appris n'exploite pas une différence directionnelle.
- POL-AMPLITUDE récent 56,218 % vs LAST 57,019 %, 39 réparations/51 dégradations (cl0 1R/45D, cl1 38R/6D). Bornes −1,832 / −1,835 / −1,832 pp vs LAST/COUNT/rotation. Le contrôle de rotation reproduit LAST exactement. Réduction du rappel de la classe 0 non compensée.
- POL-DIFFERENCE récent 56,712 %, 1R/5D, b−0,697 LAST / −0,708 COUNT / −0,701 rotation. Cap supporté max 57.683 %, réel 56.712 %. 0/12 bornes positives LAST ou COUNT8, 0/12 BA ou cap double ≥60 %, 6/12 exact LAST. Aucune preuve que les résidus relatifs à la polarité améliorent le prochain token. CUT par origine indisponible sur ce lot, aucune comparaison fictive.
