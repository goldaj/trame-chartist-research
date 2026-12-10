# D1-856 · PHASEFLAT : la mémoire des corps plats ne bat pas TWIN
Le test efface les petits corps (≤10 % de la plage H2). Il compare l’état des quatre phases depuis le début de la fenêtre à ce que peuvent décider les cinq dernières lettres seules. La fermeture principale exige que cette lecture courte ne reproduise pas la résolution d’ambiguïté de la lecture intégrale.

| Variante | Émissions sur 1 826 jours | Précision équilibrée |
|---|---:|---:|
| TWIN | — | 54,521 % |
| Mémoire intégrale, TRAIN long | 877 | 53,665 % |
| Mémoire intégrale, TRAIN court | 877 | 53,818 % |
| Même frontière, sans phase ni contenu (long) | 877 | 54,021 % |
| Pas d’exigence de désaccord avec la lecture courte (long) | 885 | 53,504 % |
| Corps exactement nul uniquement (long) | 5 | 54,571 % |

Le candidat principal change 158 décisions : **−0,856 point** par rapport à TWIN, IC 95 % apparié mensuel **[−2,289 ; +0,499]** et Brier 0,247872 contre 0,247736. Seules huit fermetures séparent les deux règles par leur nombre total ; cela ne prouve pas une identité des dates. Le témoin à corps exactement nul ne modifie qu’une décision ; son +0,051 point n’est pas à retenir comme gain et le TRAIN court y reste sous le minimum de 40. Aucun gain directionnel établi.

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/a5d61ed249c85c31d524d656e7664c0ef3a2eba4) · [Code](../../../research/token_grammar/phaseflat_d1_856.py) · [Agrégats](metrics.json). Deux exécutions CPU identiques, collision et invariance testées. Réserve 2022–26 fermée. Rejouer depuis le dépôt préparé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/phaseflat_d1_856.py out/phaseflat`.
