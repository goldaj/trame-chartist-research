# H1 — L’activité VIX CFE ne fiabilise pas le modèle horaire

| Correction des résidus CUT selon le contexte | 2020 direction | 2021 direction |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Côté CUT seul | 56,497 % | 53,603 % |
| Volume CFE seul | 56,110 % | 53,767 % |
| Intérêt ouvert seul | 56,500 % | 53,567 % |
| État conjoint volume/OI | 56,236 % | **53,876 %** |
| État conjoint, édition retardée | 56,389 % | 53,315 % |
| Âge calendaire seul | 56,490 % | 53,725 % |

Le code actuel et celui de l’édition retardée diffèrent sur **6 503 / 6 648** des 8 760 origines annuelles. État conjoint : réparations/dégradations **315/365** puis **671/667**. L'avantage +0,069 point en 2021 est incertain ([−0,934 ; +0,957] par mois) et s’inverse en 2020 (−0,595 point). Brier conjoint 0,244599 / 0,248199, CUT 0,244244 / 0,248220 : pas de gain répété.

Horloge : dernier rapport CFE libéré au minuit UTC qui suit sa prochaine séance, au plus tard à l'origine. Horaires de première réception historiques encore inconnus. Le retour des vraies réponses entraîne seulement les prévisions suivantes. Source pré-2022 et bougies utilisées identiques aux protocoles gelés ; aucune réserve ouverte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Qualification d’horloge](../20261216_world_cfe_vx_release_clock/REPORT.md).
