# VALID : concentrer presque tout le potentiel de l’oracle ne donne pas une règle de choix

Les ordres sont appris en **2017–18**, puis verrouillés. Sur le même MONITOR, CUT/TWIN **55,964 % / 55,062 %**. Que l’ordre cherche explicitement les erreurs ou simplement de nouvelles dates de désaccord change peu le potentiel. Toute réponse MONITOR n'est visible que de l’**oracle d'évaluation** ; le choix reste libre à chaque origine, sans contrainte de mois.

| Ordre et budget | Plafond H+1 | Plafond J+1 |
|---|---:|---:|
| Couvrir les erreurs TRAIN, 5 branches | 89,814 % | 90,920 % |
| Couvrir des désaccords sans labels, 10 branches | **90,418 %** | **95,057 %** |
| Couvrir des désaccords sans labels, 20 branches | 90,593 % | 97,136 % |
| Meilleurs experts individuels sur TRAIN, 10 branches | 61,286 % | 73,625 % |
| 64 ordres aléatoires, médiane à 10 branches | 60,766 % | 73,966 % |
| Tout le menu : 235/209 experts | 90,872 % | 97,686 % |

Sans voir aucun label pour ordonner, les **10** premiers experts couvrent **98,70 %** des réparations accessibles à H+1 et **93,83 %** à J+1. Avec **20** branches, J+1 couvre **98,71 %**. En revanche, la **majorité réelle** de ce même ensemble de 10 ne donne que **55,809 % / 54,452 %**. Et à J+1 la sélection gloutonne avec réponses TRAIN perd au budget 10 hors TRAIN contre le masque sans réponses (93,516 % vs 95,057 % de plafond). Un portefeuille beaucoup plus gros aide peu à atteindre un score oracle près de 100 ; ce qui manque est le choix causal sur une date donnée, et à H+1 un apport réellement nouveau sur les erreurs communes.

Le protocole exclut constantes et compléments exacts du repère sur TRAIN. Un seul expert en plus du repère ne change pas le vote majoritaire si égalité ; le nombre élevé à budget 1 est uniquement une enveloppe rétrospective. Les [agrégats](metrics.json) donnent les courbes TRAIN/MONITOR, réparations par classe et quantiles des portefeuilles aléatoires prédéfinis (pas des p-values). Rejeu `python replay.py RACINE REGISTRE.json CARTE_NATIFS.json` avec la [carte native épinglée](../20261214_valid_full_menu_sparse_router/REPORT.md). Aucun score sur la réserve.
