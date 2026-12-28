# H+1 — cycle de parité du graphe des états

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/ad0ec624261935503c6dc7ae594aa084cc292cdd). 16 archives Bitstamp natives SHA conformes, 8 737 TRAIN 2018, deux DEV 2019 de 1 441 origines chacun ; aucun accès réserve. 16 384 fixtures complètes, 5 256 différences de trajectoire de token PARITY/UNION sur mots courts, préfixes et parité des sommets vérifiés ; deux sorties identiques SHA256 054569b8d0e0f0956b5687edc437a594549d891c75acdc49fb9b96acf9e362e1.

| Bras | Août-sept. BA % | R/H vs LAST | Borne Δ pp | Nov.-déc. BA % | R/H vs LAST | Borne Δ pp |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 55.108 | 0/0 | 0.000 | 56.913 | 0/0 | 0.000 |
| STATE | 55.108 | 0/0 | 0.000 | 56.913 | 0/0 | 0.000 |
| AGE | 55.108 | 0/0 | 0.000 | 56.913 | 0/0 | 0.000 |
| PARITY | 54.630 | 30/36 | -1.313 | 57.271 | 44/39 | -0.582 |
| UNION | 54.934 | 24/25 | -0.704 | 55.779 | 35/51 | -2.065 |
| RETURN | 54.846 | 13/16 | -0.633 | 56.075 | 37/49 | -1.741 |
| FIX4 | 55.598 | 47/39 | -0.441 | 55.979 | 39/52 | -1.895 |
| CLOCK-LAG | 53.832 | 55/72 | -2.023 | 56.281 | 60/69 | -2.074 |
| TOKEN-LAG | 54.594 | 16/23 | -1.190 | 56.371 | 40/48 | -1.514 |

PARITY ne transporte pas un gain : −6 réponses nettes première fenêtre, +5 seconde mais borne −0,582 pp. Le témoin UNION est battu en deuxième fenêtre (borne +0,232 pp) mais pas en première ; horloge retardée non battue avec borne positive. Les codes PARITY/UNION diffèrent sur 918/935 origines, PARITY/RETURN 921/937 (différences de contenu, pas décompte de coupes). STATE et AGE reproduisent exactement LAST dans les deux DEV. La nouveauté d'ordre est présente sans utilité directionnelle confirmée. FIX4 légèrement meilleur sur première fenêtre, borne négative et échec seconde. Le témoin CLOCK-LAG déplace les fermetures d'une heure ; le premier fragment peut être plus long, ce qui ne permet pas de revendiquer des mots initiaux identiques.

**18 évaluations causales, aucune promotion.** Cibles strictement appariées, CUT gelé à titre descriptif seulement ; pas de comparaison non appariée, pas de réserve ni de score commercial. Reproduire `python run.py <2018H1> <2018Q3> <2018Q4> <2019>` avec fichiers natifs SHA du code. Les données source ne sont pas redistribuées.
