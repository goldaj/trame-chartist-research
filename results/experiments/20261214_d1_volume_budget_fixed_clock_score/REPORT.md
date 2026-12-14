# J+1 · À la même heure de coupe, le volume aide contre le quota, pas contre TWIN

Les trois bras émettent aux mêmes heures sur les **365 jours 2021**. Le signe du volume diffère du quota **47** fois, dont 22 erreurs TWIN traitables dans ce masque. Un oracle sans dégâts plafonnerait à **61,702 %** ; le modèle réel n'exploite pas cette couverture.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Signe du quota | 51,846 % | 0,252288 | 36 / 50 |
| Signe du volume à la même coupe | 53,545 % | 0,250884 | 24 / 32 |
| Signe des volumes tournés dans le même préfixe | 50,496 % | 0,252191 | 22 / 41 |

Le volume passe devant le témoin quota de **1,699 point** (IC descriptif [−2,598 ; +6,142]) et devant la rotation de **3,049 points** ([−0,480 ; +6,755]), sans écart confirmé. Il reste sous TWIN de **2,153 points** ([−6,438 ; +1,499]) et son Brier est moins bon. La [course à budget séparé](../20261214_d1_past_volume_budget_race/REPORT.md) ne validait pas de gain non plus. Le fait de contrôler la durée évite une attribution ambiguë, sans rendre le champ plus prédictif.

TRAIN 364 cibles 2020, UTC et suffixe muté vérifiés. Volume signé par variation du dernier prix, pas par initiateur. Aucun prix ou résultat par jour publié, réserve tenue fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
