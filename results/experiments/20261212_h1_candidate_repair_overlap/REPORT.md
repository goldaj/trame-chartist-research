# H+1 : trois pistes corrigent des erreurs différentes, sans savoir lesquelles choisir

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu des [piles signées](../20261212_h1_signed_survivor_stack_pilot/REPORT.md), du [double franchissement M1](../20261212_h1_barrier_order_pilot/REPORT.md) et de la [pente VIX](../20261212_h1_vix_term_pilot/REPORT.md), avec repli CUT et même référence sur **43 800 origines**.

| Règle figée | Corrections / nouvelles erreurs | Corrections propres à cette règle dans le trio |
|---|---:|---:|
| Piles | 2 262 / 2 917 | 1 977 |
| Franchissements M1 | 559 / 694 | 366 |
| Pente VIX | 1 820 / 1 954 | 1 638 |

En combinant a posteriori les bonnes corrections et en écartant toutes les mauvaises, un **oracle** en récupère 4 307 et plafonne à **65,439 %**, contre CUT **55,714 %**. Atteindre 60 % demanderait de sélectionner **44,07 % du gain pondéré maximal**, même sans nouvelle erreur. Cela mesure seulement la quantité d'erreurs théoriquement récupérables, pas la qualité d'un sélecteur. La règle préfixée qui exige l'accord d'au moins deux sources donne **55,680 %**, **326** corrections et **332** nouvelles erreurs. La diversité des erreurs est réelle ; le consensus ne sait pas isoler les bonnes. La priorité est une validation d'un critère causal de correction, pas une autre fusion indiscriminée. Aucun objectif ni réserve atteints, aucune prédiction par cas publiée.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_candidate_repair_overlap/check.py PILOTE_PILES GRAM_PILES PILOTE_BARRIÈRES GRAM_BARRIÈRES PILOTE_VIX PRÉFIXE_CBOE`.