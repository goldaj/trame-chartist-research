# H+1 — Le risque SPF ne dépasse pas CUT, même quand le masque couvre assez d’heures

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json) · [Registre](../20261213_world_spf_recess_2017_2021_register/register.json)

| Fenêtre après publication admissible | Heures uniques | Révision à trimestre fixe | Glissant | Retard d’une édition | Calendrier (hausse) | Plafond sans dommage |
|---|---:|---:|---:|---:|---:|---:|
| 6 h | 102 | 55,685 % | 55,691 % | 55,676 % | 55,688 % | 55,810 % |
| 24 h | 408 | 55,635 % | 55,666 % | 55,626 % | 55,631 % | 56,117 % |
| 7 j | 2 856 | 55,273 % | 55,367 % | 55,337 % | 55,236 % | 58,576 % |
| 30 j | 12 240 | 54,207 % | 54,478 % | 54,321 % | 54,179 % | 68,179 % |

**CUT = 55,714 % sur les mêmes 43 800 origines**. Aucune règle signée ne le dépasse, et la révision fixe perd tant en 2017–19 qu’en 2020–21 aux quatre durées. Même une correction parfaite n’atteindrait pas 60 % sur le masque à sept jours ; le plafond du masque à 30 jours n’est ni une précision observée ni une indication pour choisir des erreurs. Exemple à 30 jours : la révision fixe répare 2 284 hausses, mais crée 2 665 nouvelles erreurs sur les baisses, contre 443 baisses réparées et 613 hausses abîmées. Ce signe ne fait pas une correction équilibrée. Le [pilote quotidien](../20261213_d1_spf_fixed_target_revision/REPORT.md) ne valide pas non plus la révision fixe, sans échantillon de confirmation indépendant.

17 parutions distinctes pour toutes les fenêtres ; règle active à 04:00/05:00 UTC le lendemain de la parution, pas au trimestre de référence. Deux lectures concordantes, CUT et grille UTC native, pas d’ajustement ni valeur par cas publiée, réserve intacte. Rejouer : `python run.py ARCHIVE_LOCALE_CUT ../20261213_world_spf_recess_2017_2021_register/register.json`.
