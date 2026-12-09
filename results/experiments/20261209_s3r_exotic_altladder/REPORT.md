# H1-838 · ALTLADDER

**Des sous-suites alternées changent la ponctuation, sans mieux prédire l’heure suivante.** L’une cherche des mouvements d’amplitude strictement croissante et de signes alternés, l’autre des amplitudes décroissantes. On coupe quand le leader strict s’inverse alors que les deux chaînes atteignent au moins trois. Les égalités n’effacent pas le leader. La fixture montre une égalité à la cinquième minute, puis une fermeture à la sixième ; elle ne change pas si on prolonge le chemin.

Sur **43 795 heures appariées**, 2017–21 : **25 919** fermetures à la minute (59,18 %, médiane 15 min), **2 935** lorsque les étapes doivent être contiguës, **222** sur bougies 5 min. TRAIN court 17 416 origines et 6 078 fermetures minute, long 34 619 et 11 453 fermetures.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT apparié | — | 55,716 % | 55,716 % |
| Inversion de leader M1 | 25919 | 55,675 % | 55,709 % |
| Sous-suites contiguës | 2935 | 55,706 % | 55,729 % |
| Égalité plutôt que bascule | 38608 | 55,697 % | 55,708 % |
| Inversion de leader 5 min | 222 | 55,686 % | 55,679 % |

Le modèle principal change **201 décisions**, cède **0,007 point** à CUT (IC apparié par mois 95 % [−0,069 ; +0,060]) et donne **55,707 %** sur les 43 800 origines, contre **55,714 %**. TRAIN long progresse nominalement face au TRAIN court de cette même règle, pas face à CUT.

**Redondance du token :** une longueur maximale croît d’au plus un par mouvement. Leur différence ne peut donc pas passer d’un signe strict à l’autre sans traverser zéro. À la coupe, son amplitude brute vaut exactement un et son signe est le nouveau leader. Une des deux longueurs se déduit donc de l’autre et du leader : le nombre de champs n’est pas le nombre d’informations. Contrôle numérique sur 4 096 trajectoires simulées, écart d’arrondi maximal inférieur à 10⁻¹⁵. Ce constat est descriptif et ne modifie pas le modèle préenregistré. Réserve 2022–26 fermée, aucun ordre, aucun prix ou résultat individuel publié. Or non testé ici.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/altladder_h1_838.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/altladder_h1_838.py <sortie>`.
