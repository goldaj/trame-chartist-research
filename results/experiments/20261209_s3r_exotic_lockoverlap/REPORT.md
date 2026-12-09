# H1-848 · LOCKOVERLAP

**Un recouvrement ordonné entre prix et volume ne constitue pas un gain établi.** Deux signaux s'allument et s'éteignent selon le rendement sur trois barres et le volume par rapport aux cinq précédentes. Après contraction des états répétés, rechercher prix seul → les deux → volume seul → aucun. Les courses déjà ouvertes avant la fenêtre sont censurées ; on n’invente pas leur début. La fixture montre la ponctuation au dernier état et l’absence de ponctuation si le prix était déjà actif à l’ancre. Une bougie ultérieure ne change pas la preuve.

Sur **43 795 heures appariées**, 2017–21 : **10 883 fermetures à la minute (24,85 %)**, après 17 min (médiane) et avec un chevauchement de 1 min (médiane). À 5 min, **682 fermetures** ; des fenêtres de trois et cinq barres y observent des durées différentes. TRAIN court 17 416 origines et 3 374 fermetures, TRAIN long 34 619 et 6 198 fermetures.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Prix entre et sort premier, M1 | 10883 | 55,726 % | 55,728 % |
| Volume entre et sort premier, M1 | 7278 | 55,717 % | 55,703 % |
| Volume emboîté dans le prix, M1 | 11833 | 55,700 % | 55,703 % |
| Prix entre et sort premier, 5 min | 682 | 55,721 % | 55,716 % |

Sur les 43 800 origines, le modèle principal ne change que **12 décisions**. Écart **+0,014 point** (IC mensuel apparié [−0,002 ; +0,032] ; borne corrigée négative) et Brier légèrement dégradé. Davantage de structures observables ne signifie pas davantage de décisions correctement changées. Les fenêtres invalides et les fragments ouverts conservent CUT. Aucun prix ou résultat individuel publié, aucun ordre, réserve 2022–26 fermée, or non testé.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/lockoverlap_h1_848.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/lockoverlap_h1_848.py <sortie>`.
