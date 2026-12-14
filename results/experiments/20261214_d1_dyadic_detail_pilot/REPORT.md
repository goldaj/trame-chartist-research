# D1 : le découpage dyadique change bien les frontières, pas dans le bon sens

Transfert marché de [la fixture GRAM](../20261214_gram_lifting_phase_boundary/REPORT.md), sur **362 mêmes jours** ; TWIN **55,853 %**. Les phases 0 et 1 commencent respectivement à 00 et 01 UTC du jour source. Même contenu de détail signé pour les trois premiers bras ; seul le découpage change. Les témoins s'expriment sur le masque d'émission du parseur traité et reviennent à TWIN en cas de zéro.

| Précision équilibrée sur tout le lot | Phase 0 | Phase 1 |
|---|---:|---:|
| Frontière par détail signé | **49,701 %** | **53,380 %** |
| Frontière par rythme des discordances | 52,754 % | 55,319 % |
| Coupure fixe, même détail signé | 55,771 % | 51,432 % |
| Détail total, sans découpage | 52,736 % | 50,318 % |
| Sens du rendement sur la fenêtre | 47,545 % | 49,511 % |

**254/259** émissions pour les deux phases. Les frontières diffèrent du témoin de cadence sur **154/187** jours ; le candidat change 134/123 décisions dont **56/57** réparations, pour **78/66** dommages. Le meilleur plafond global du candidat sans dommage est **57,656 %**. La phase modifie fortement le comportement et ne doit pas être choisie après lecture de ces résultats. Aucun candidat promu.

Précontrôle UTC (3 fixtures) passé ; rejet de la première fenêtre sans clôture initiale en 2021. Dernière clôture source 23 h UTC au plus tard, origine minuit UTC. `python replay.py ARCHIVE_1MIN_2021 TWIN.npz` avec NumPy ; empreintes dans le code. Pas de fit ni d'accès à la réserve.
