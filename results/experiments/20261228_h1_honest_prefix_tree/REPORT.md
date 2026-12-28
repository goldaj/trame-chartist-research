# Transfert H+1 de l'arbre de préfixes à validation chronologique honnête

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/271c3cbfe4a565b2089818d0b21d634b7215bdef/results/experiments/20261228_h1_honest_prefix_tree/PROTOCOL.md). 16 évaluations, 630 fixtures, mêmes règles que J1. Quatre métriques BA/brut de LOOKUP exactement reproduites. 8 726 TRAIN 2018, A 5 817/B 2 909, 1 430+1 430 origines DEV 2019. Arbre fixe par ordre de préfixe, enfants minimum10 sur A, arête conservée seulement si B a au moins5 cas par classe et aucune perte nette dans chacune, gain brut strict. Pas de retuning.

| Bras | Août–sept BA % | Nov.–déc. BA % |
|---|---:|---:|
| LAST-FULL | 55,122 | 56,861 |
| LAST-A | 55,122 | 56,861 |
| LAST-B | 55,122 | 56,861 |
| LOOKUP-FULL | 51,352 | 53,357 |
| FULL-PREFIX | 51,745 | 53,975 |
| A-PREFIX | 52,741 | 52,219 |
| A-PRUNED | 55,122 | 56,861 |
| REFIT-PRUNED | 55,122 | 56,861 |

**525 feuilles en FULL-PREFIX, 367 en A-PREFIX, deux après élagage sur B et deux après réestimation.** 884/2909 décisions de B modifiées par élagage; les deux arbres finaux reproduisent exactement LAST-FULL sur 2860 origines, comme LAST-A et LAST-B. A-PREFIX perd 30/65 correctes nettes face à LAST sur les deux fenêtres, borne−4,456/−7,165 pp et LOOKUP perd57/51. Le garde-fou évite les dégradations mais ne trouve aucun raffinement qui s'y maintienne. Même constat que les six arbres J+1 (deux racines finales chacun). Ce n'est pas une preuve d'impossibilité de toute grammaire hiérarchique : l'ordre fixe et le Pareto strict limitent la classe des solutions et les petits raffinements à bénéfice déséquilibré. Pas de raison de desserrer le seuil après lecture de ces résultats.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4> <2019-four-months>`, Python/NumPy un thread CPU. 16 fichiers SHA256 vérifiés, aucune nouvelle archive, ni prix/poids/structure de feuilles exportés. Fenêtres DEV exploratoires, CUT non apparié. Réserve fermée, aucun 60 % confirmé.
