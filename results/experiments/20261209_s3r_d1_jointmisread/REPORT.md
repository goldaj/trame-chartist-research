# D1-730 JOINTMISREAD · Fermer une phrase au premier échec conjoint
 
Le dernier signe horaire et le vote des signes minute de la même heure peuvent désigner le même sens. La clause se ferme au premier cas où **les deux lectures se trompent ensemble** sur l’heure suivante déjà close. La clôture ne connaît ni le jour à prévoir ni une heure encore ouverte. Au moins un tel événement survient dans chacun des **1 826 jours** ; le témoin minute retardé en trouve dans 1 824, donc la simple présence n’est pas discriminante.
 
| Lecture | TRAIN 2015–16 (705 jours) | TRAIN 2013–16 (1 433 jours) |
|---|---:|---:|
| Échec conjoint minute–heure | 53,139 % | 53,088 % |
| Erreur du signe horaire seul | 53,741 % | 53,893 % |
| Échec conjoint, vote minute décalé | 53,758 % | 53,520 % |
| Tranche fixe | 52,537 % | 52,622 % |
| TWIN | 54,521 % | 54,521 % |
 
L’échec conjoint perd **0,805 point** face à la lecture horaire seule en TRAIN long (IC95 % par mois **−2,034 à +0,441**). Étendre TRAIN donne **−0,051 point** sur le candidat (IC −0,999 à +0,871). Les minutes changent la règle de découpe mais n’établissent pas de gain dans cette version. Zéro exclusion pour incohérence des signes horaires reconstruits dans le lot cible. Les origines et la direction BTC/USD ne changent pas.
 
Pas de PAXG antérieur au listing, variante or séparée à envisager seulement avec données minute vérifiées après listing. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/jointmisread_d1_730.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/jointmisread_d1_730.py joint730/a`.
