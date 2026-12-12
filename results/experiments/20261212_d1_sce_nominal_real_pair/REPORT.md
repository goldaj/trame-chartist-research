# D1 : nominal Treasury moins anticipation SCE ne bat pas TWIN

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Provenance du SCE](../20261212_world_sce_2017_bridge/REPORT.md). **1 001 jours TRAIN / 705 MONITOR**, associés à **33 / 24 éditions** (18 / 17 blocs de niveau à un an) ; les répétitions quotidiennes ne sont pas de nouvelles enquêtes. Même origine de prévision, précontrôle clôture UTC, jointures as-of, préfixe et changement d'heure vérifiés. Deux archives nominales annuelles et une archive décennale du [Trésor](https://home.treasury.gov/resource-center/data-chart-center/interest-rates), taux TIPS au 10 ans du même jour de mesure et gardes hypothétiques prudentes.

| Bras sur 705 jours | Précision équilibrée | Brier | Réparations / dégradations |
|---|---:|---:|---:|
| TWIN | 56.431 % | 0.246134 | 0 / 0 |
| Nominal 1 an | 53.359 % | 0.246098 | 38 / 51 |
| Nominal + âges | 54.252 % | 0.246089 | 40 / 48 |
| Nominal − SCE + âges | 51.679 % | 0.246867 | 94 / 108 |
| Nominal − SCE retardé + âges | 51.331 % | 0.246631 | 79 / 98 |
| TIPS 10 ans + âges | 55.857 % | 0.246240 | 19 / 27 |

**Conclusion.** TWIN 56,431 % contre **51,679 %** pour le taux ex ante approché (−4,752 pt, IC95 descriptif par édition **[−8,264 ; −1,336]**). Le bras ex ante ne bat ni nominal + âges (−2,573 pt, IC [−5,318 ; −0,007]) ni TIPS + âges (55,857 %). Face au témoin avec SCE retardé d’une édition, le gain de 0,348 pt est incertain ([−1,460 ; +1,966]). Les profils diffèrent nettement : ex ante **55,709 % en 2020 / 48,093 % en 2021** contre **56,696 % / 55,846 %** pour TWIN, sur 366 puis 339 jours. TIPS + âges est au-dessus de TWIN en 2020 mais au-dessous en 2021. Ne pas sélectionner une année a posteriori.

Les deux âges contrôlent le calendrier, mais la comparaison `nominal − SCE` remplace le nominal plutôt que mesurer un effet causal ou garantir une amélioration à n’importe quel horizon. La suite rigoureuse si ce signal mérite d'être repris serait une ablation à trois termes (nominal, SCE et leur écart) avec contrôle d’alias, ou un autre historique d’anticipations qualifié. Aucune réserve ni recommandation financière. Rejeu CPU un fil depuis données qualifiées et archives aux empreintes dans le code.
