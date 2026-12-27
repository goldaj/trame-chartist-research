# Corps de bougie et intervalle d'ouverture H+1

**Verdict : pas de gain établi.** 8 734 heures TRAIN 2018, 2 876 heures DEV 2019. Le signe du corps est identique au signe close-to-close dans 94,193 % des origines, mais ses 167 changements de décision font 77 réparations et 90 dégradations. L'intervalle d'ouverture est nul dans 15,925 % des cas, dominant en magnitude logarithmique dans 11,439 %. Employé seul, il ne prédit presque rien. La relation croisée JOINT conserve la cible close-to-close, mais son bénéfice de +0,048 point est compatible avec zéro.

| Règle | BA | Écart LAST (pp) | Borne inf. (pp) | Réparations / dégradations |
|---|---:|---:|---:|---:|
| LAST | 55.946 % | 0.000 | 0.000 | 0 / 0 |
| BODY | 55.526 % | -0.420 | -1.063 | 77 / 90 |
| GAP | 50.162 % | -5.784 | -8.000 | 683 / 857 |
| JOINT | 55.994 % | 0.048 | -0.416 | 34 / 31 |
| DOM | 55.614 % | -0.332 | -0.991 | 68 / 74 |
| LAG | 49.648 % | -6.298 | -8.370 | 605 / 801 |

Dans la strate descriptive de 167 désaccords, LAST 52,666 %, BODY 47,334 % ; accord 2 709 origines, tous deux 56,077 %. Ne pas sélectionner ces strates pour modifier l'objectif. L'ouverture différente de la clôture précédente n'est pas une anomalie d'exécution ou une mesure du bid-ask ; elle ne permet pas de déduire une causalité de marché. 

Protocole avant ajustement : 2c3706d83967a74ef493e5554ca6d4970481df92. Six bras, deux exécutions identiques, 0,68 s cumulées Python 3/NumPy 2.3.5, SHA-256 des fichiers natifs vérifiés. Aucune discontinuité franchie : chaque origine exige 25 heures antérieures et la prochaine heure dans le même segment. Bootstrap 1000 blocs 24 h par segment, PCG64 graine 20261227. Reproduction : python runner.py <12 mois répartis dans trois dossiers Q1/2,Q3,Q4> <4 mois 2019>. Fichiers d'origine identifiés par hash dans metrics.json. CUT 55,308 % historique, non apparié. Données 2022–26 non consultées. Aucune promotion ni conclusion financière.
