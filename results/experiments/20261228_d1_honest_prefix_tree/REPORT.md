# Arbre de préfixes à validation chronologique honnête J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/51c33edae94d263fc3530f60388a713222e0d0f2/results/experiments/20261228_d1_honest_prefix_tree/PROTOCOL.md). 48 évaluations, 630 fixtures (dont 625 décisions de petites tables). 6/6 BA LOOKUP-FULL reproduites exactement du lot context factorisé, mêmes dates et origine t33. L'ordre des champs et le seuil de support min10 fixés ; validation B dernier tiers du TRAIN, aucun regard sur DEV pour retenir les branches.

| DEV | LAST-FULL | LAST-A | LAST-B | LOOKUP-FULL | FULL-PREFIX | A-PREFIX | A-PRUNED | REFIT-PRUNED |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 44,059 | 55,941 | 44,690 | 46,750 | 46,799 | 44,059 | 44,059 |
| 2016 | 46,932 | 46,932 | 53,068 | 51,767 | 53,599 | 48,077 | 46,932 | 46,932 |
| 2017 | 46,597 | 53,403 | 46,597 | 49,348 | 52,345 | 49,117 | 53,403 | 46,597 |
| 2018 | 44,368 | 44,368 | 55,632 | 50,852 | 48,638 | 48,980 | 44,368 | 44,368 |
| 2019 | 51,005 | 51,005 | 51,005 | 55,127 | 55,176 | 58,700 | 51,005 | 51,005 |
| 2020–21 | 57,362 | 57,362 | 57,362 | 49,643 | 49,226 | 50,795 | 57,362 | 57,362 |

BA en %. 
| TRAIN avant | A/B | Feuilles FULL | Feuilles A | Feuilles A après élagage / REFIT | Décisions B changées par élagage |
|---|---:|---:|---:|---:|---:|
| 2015 | 708/354 | 70 | 44 | 2/2 | undefined |
| 2016 | 951/476 | 98 | 64 | 2/2 | undefined |
| 2017 | 1195/598 | 116 | 77 | 2/2 | undefined |
| 2018 | 1438/720 | 137 | 98 | 2/2 | undefined |
| 2019 | 1682/841 | 155 | 106 | 2/2 | undefined |
| 2020 | 1925/963 | 173 | 125 | 2/2 | undefined |

**Les six arbres élagués reviennent à exactement deux feuilles : LAST-A. Les six réestimations de feuilles reviennent exactement LAST-FULL.** Sur le TRAIN récent 125 feuilles apprises sur A, 2 après élagage utilisant B, 448/963 décisions de B changent. Aucune branche du modèle final ne survit à la règle de maintien (au moins cinq exemples de chaque classe, pas de dégradation nette par classe, gain brut strict) en remontant jusqu'aux racines. Ce résultat n'écarte pas tous les arbres possibles : ordre figé, minimum10, critère Pareto strict pouvant rejeter des gains biaisés vers une classe. Il exclut ici la valeur supplémentaire d'une grammaire qui satisfasse ce protocole.

A-PREFIX 58,700 % en2019 vs LAST51,005, +28 nettes et borne descriptive +0,846 pp, **mais n'est pas retenu par validation B** et récent50,795 vs57,362 (−47 nettes). Le FULL-PREFIX récent49,226 et LOOKUP49,643. Le garde-fou évite la dégradation récente au prix de ne pas capter le gain isolé. LAST-A/B diffèrent entièrement en certaines fenêtres anciennes (2015/16/18 dernier tiers inverse, 2017 premier) ; cela confirme l'instabilité du repère par régime et ne justifie pas de choisir le tiers selon DEV.

Reproduction : `node run.js <CSV borné lignes 1–3654>`, V8 monothread 4,7 s. 2012–21 seulement, FNV1a64 8bc16902c74ab2e0, Git SHA a8f2da91cb00fce75117ba5bf000384f240abd56. Aucun nouvel accès source ni prix/poids/structure par feuille exportés. TWIN gelé non apparié, réserve fermée, pas de promotion.
