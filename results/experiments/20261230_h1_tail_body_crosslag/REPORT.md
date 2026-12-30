# Décalage orienté mèches-corps H1

**Non promu.** [Gel préalable](PREREGISTRATION.md) `00e61020afd114f8673fd5840849c749db53bedd`; [code](run.py), [agrégats](metrics.json). Réserve 2022–2026 fermée.

16 SHA-256 vérifiés, 4215 TRAIN/4416 CAL, 2 × 1335 origines 2019, 112/112 BA parent reproduites, 12 scores nouveaux, 124 évaluations/rejeux. 105 bougies géométriques et 6 561 mots synthétiques, distinctions par rotation 4 272/4 272/4 664, 364 préfixes; 2 exécutions CPU identiques (18,090/17,860 s), SHA-256 de sortie `0253d97e7e893a93cf20a03cab6cb20811d3704f6e4a1bfdeebd8129b49f9fc8`. Commande : `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py <2018S1> <2018Q3> <2018Q4> <2019>`. Aucun résultat individuel.

|Fenêtre|Bras|BA %|b LAST|b COUNT8|b rotation|R/D vs LAST|Support double|Cap double %|Codes ≠ SIGNED|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|2019AugSep|TAIL-LEADS-BODY|54.954|0.000|-0.632|0.000|0/0|1334/1335|55.497|1140|
|2019AugSep|TAIL-LEADS-BODY-ROT|54.954|0.000|-0.632|0.000|0/0|1335/1335|55.146|1156|
|2019AugSep|BODY-LEADS-TAIL|54.954|0.000|-0.632|0.000|0/0|1332/1335|54.954|1158|
|2019AugSep|BODY-LEADS-TAIL-ROT|54.954|0.000|-0.632|0.000|0/0|1335/1335|54.954|1186|
|2019AugSep|TAIL-BODY-NET|54.954|0.000|-0.632|0.000|0/0|1335/1335|54.954|1052|
|2019AugSep|TAIL-BODY-NET-ROT|54.954|0.000|-0.632|0.000|0/0|1335/1335|55.087|1081|
|2019NovDec|TAIL-LEADS-BODY|57.019|0.000|-0.157|0.000|0/0|1328/1335|57.019|1121|
|2019NovDec|TAIL-LEADS-BODY-ROT|57.019|0.000|-0.157|0.000|0/0|1330/1335|57.019|1112|
|2019NovDec|BODY-LEADS-TAIL|57.019|0.000|-0.157|0.000|0/0|1330/1335|57.019|1112|
|2019NovDec|BODY-LEADS-TAIL-ROT|57.019|0.000|-0.157|0.000|0/0|1331/1335|57.019|1145|
|2019NovDec|TAIL-BODY-NET|57.019|0.000|-0.157|0.000|0/0|1335/1335|57.019|1066|
|2019NovDec|TAIL-BODY-NET-ROT|57.019|0.000|-0.157|0.000|0/0|1335/1335|57.238|1074|

### Lecture

Les douze bras/fenêtres reproduisent LAST **exactement** (54,954 puis57,019 %, zéro réparation/dégradation, bornes vs COUNT8 négatives). Toutes les variantes réelles ont en fenêtre récente un plafond double égal à LAST malgré leurs cellules et un support de 1328–1335/1335. Le contrôle NET-ROT atteint un plafond rétrospectif 57,238 %, le maximum de la série, sans modifier la décision. Le contraste entre code et décision est donc total : même un arbitre par cellule conditionné sur support partagé ne dispose pas ici de marge réelle. Le contre-exemple synthétique confirme que les trois codes diffèrent sous rotation ; l'échec n'est pas une identité algébrique. À J1, [l'expérience de décalage temporel](../20261230_d1_tail_body_crosslag/REPORT.md) a au contraire changé des décisions et dégradé la BA ; ne pas assimiler absence de bascule et mauvais routage. 0/12 b positive LAST ou COUNT8, 0/12 BA/cap≥60, 12/12 alias LAST. Aucune réouverture de la réserve.
